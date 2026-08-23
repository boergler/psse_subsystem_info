import psse35
import psspy

from subsystem_info import subsystem_info

case_file = r'C:\data\<your case file>.sav'
no_of_buses = 150000
area = int(<your area>) 
subsystem_id = 0

psspy.psseinit(no_of_buses)
psspy.case(case_file)
psspy.bsys(subsystem_id,1,[0.1,999.],1,[area],0,[],0,[],0,[])
data = subsystem_info(psspy, 'bus', ["NAME", "NUMBER", "PU"],sid=subsystem_id)

for bus in data:
    print(bus)

