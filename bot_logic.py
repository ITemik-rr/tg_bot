import random


def gen_facts():
    facts =[ "Настольный теннис — олимпийский вид спорта, спортивная игра с мячом, в которой используют специальные ракетки и игровой стол, разграниченный сеткой пополам. ","История игры начинается с конца XIX века","Главные международные турниры — Чемпионат мира и Олимпийские игры."]
    facts2 = random.choice(facts)
    return facts2
 

def send_pass(pass_lenth):
    elements = "+-/*!&$#?=@<>123456789"
    password = ""
    for i in range(pass_lenth):
        password += random.choice(elements)
    return password

def rand_coin():
    flip = random.randint(0 , 2)
    if flip == 0:
        return "Орёл"
    else:
        return "Решка"
    
def rand_lesson():
    lesson  = ["https://video-preview.s3.yandex.net/mgMBXAIAAAA.mp4","https://video-preview.s3.yandex.net/ivxUVgIAAAA.mp4","https://video-preview.s3.yandex.net/_zR9PgIAAAA.mp4"]
    lesson2 = random.choice(lesson)
    return lesson2
 
def rand_match():
    matchs = ["https://yandex.ru/video/preview/6112578534902853853?from=tabbar&parent-reqid=1754996664274552-13010543960608787299-balancer-l7leveler-kubr-yp-sas-68-BAL&reqid=1754996637254596-5663070605511680574-balancer-l7leveler-kubr-yp-sas-68-BAL&suggest_reqid=456619599173850528566298910222969&text=table+tennis+full+match" ,  "https://yandex.ru/video/preview/144913907808653527?from=tabbar&parent-reqid=1754996756564456-945145543033557223-balancer-l7leveler-kubr-yp-sas-68-BAL&text=table+tennis+full+match", "https://yandex.ru/video/preview/4654993915316349595?from=tabbar&parent-reqid=1754996756564456-945145543033557223-balancer-l7leveler-kubr-yp-sas-68-BAL&text=table+tennis+full+match" , "https://yandex.ru/video/preview/15785873742688080420?from=tabbar&parent-reqid=1754996954871607-928099224813365481-balancer-l7leveler-kubr-yp-klg-67-BAL&reqid=1754996756564456-945145543033557223-balancer-l7leveler-kubr-yp-sas-68-BAL&suggest_reqid=456619599173850528566724809448086&text=timo+boll+mattias+falck"]
    matchs2 = random.choice(matchs)
    return matchs2