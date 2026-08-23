import psse35
import psspy

from subsystem_info import subsystem_info

case_file = r'C:\gdata\TPL-001\2026\3_Dynamics\4_Study2\P1\2026TPL-DS35-RED-FINAL-27L\2026TPL-DS35-RED-FINAL-27L.sav'
no_of_buses = 150000
area = 524
subsystem_id = 0

psspy.psseinit(no_of_buses)
psspy.case(case_file)
psspy.bsys(subsystem_id,1,[0.1,999.],1,[area],0,[],0,[],0,[])
data = subsystem_info(psspy, 'bus', ["NAME", "NUMBER", "PU"],sid=subsystem_id)

for bus in data:
    print(bus)

