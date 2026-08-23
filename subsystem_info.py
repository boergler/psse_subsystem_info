from itertools import groupby
from operator import itemgetter
attr_type = itemgetter(0)

"""
This is a modifed code derived from the following web page:
# http://www.whit.com.au/blog/2011/08/designing-easier-subsystem-data/

The file was modified to work in both Python version 2 and 3.
There is additional flag logic for use with load information.
"""

def subsystem_info(psspy, name, attributes, sid=-1, inservice=True):
    """
    Returns requested attributes from the PSS(r)E subsystem API
    for the given subsystem id and subsystem element name.
    e.g. to retrieve bus attributes "NAME", "NUMBER" and "PU"
      
      subsystem_info(psspy, 'bus', ["NAME", "NUMBER", "PU"])
      
    where the 'bus' `name` argument comes from the original
    
    PSS(r)E subsystem API naming convention found in Chapter 8 of the
    PSS(r)E API.
    abusint  # bus
    amachint # mach
    aloadint # load
    Args:
      inservice [optional]: True (default) to list only information
         for in service elements;
      sid [optional]: list only information for elements in this
         subsystem id (-1, all elements by default).  
    
    """
    
    name = name.lower()
    gettypes = getattr(psspy, 'a%stypes' % name)
    apilookup = {
            'I': getattr(psspy, 'a%sint' % name),
            'R': getattr(psspy, 'a%sreal' % name),
            'X': getattr(psspy, 'a%scplx' % name),
            'C': getattr(psspy, 'a%schar' % name), }

    result = []
    ierr, attr_types = gettypes(attributes)

    for k, group in groupby(zip(attr_types, attributes), key=attr_type):
        func = apilookup[k]
        strings = list(list(zip(*group))[1]) #a little obfuscation gymnastics here to enable Python 2 and 3

        if inservice:
            flag = 1
        else:
            if name == 'load': #Loads have a more complicated flag.
                flag = 4 #All Loads for all busses
            else:
                flag = 2

        if name in ['brn','trn','tr3']:
            ierr, res = func(sid, flag=flag, ties=3, string=strings)
        else:
            ierr, res = func(sid, flag=flag, string=strings)
        result.extend(res)

    return list(zip(*result))
