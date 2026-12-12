from robot_config import *
from robot_PID import *
from robot_util import *
from pybricks.tools import run_task, multitask, wait, hub_menu


# Mission selection menu
selected = hub_menu("1", "2", "3", "4", "5", "6")

if selected == "1":
    import Route1

elif selected == "2":
    import Route2

elif selected == "3":
    import Route3
 
elif selected == "4":
    import Route4

elif selected == "5":
    import Route5

elif selected == "6":
    import Route6
