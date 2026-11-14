from pybricks.tools import hub_menu

# Mission selection menu
selected = hub_menu("1", "2", "3", "4", "5", "6")

if selected == "1":
    import Route0

elif selected == "2":
    import Route0_p2

elif selected == "3":
    import Route1

elif selected == "4":
    import Route2

elif selected == "5":
    import Route3

elif selected == "6":
    import Route4
