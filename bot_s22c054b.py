BOT_NAME = "dindoy"


# Эхэнд хамтарч, тусгаар урвалтыг уучилна. Давтагдсан урвалтад D-ээр хариулна.
def bot_s22c054b(my_history, opp_history, rnd):
    recent = opp_history[-6:]
    if recent.count("D") >= 3 or recent[-2:] == ["D", "D"]:
        return "D"
    return "C"
