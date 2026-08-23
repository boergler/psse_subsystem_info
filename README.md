# psse_subsystem_info
More easily pull subsystem information from a subsystem defined in PSS®E

This code is useful for stitching together PSS®E data retrieval API function
return data into a single data structure. 

For example, the following call with return a list of tuples in lieu of 
the user needing to call the three functions abuschar, abusint, and abusreal.

subsystem_info(psspy, 'bus', ["NAME", "NUMBER", "PU"])
