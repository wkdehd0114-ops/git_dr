#파이썬 코드로 실습합니다
#헬스 운동 루틴 추천 프로그램

def weight_rmd(select):
    if select == "press" :
        slc_press = input("어깨 위주인가요? , 가슴 위주인가요? - '어깨' 또는 '가슴'으로 입력 : ").strip(" ")
        if slc_press == "어깨":
            return "추천 루틴 : OHP - 인클스미스벤치 - 스미스 숄프 - 사레레 - 프론트 레이즈 - 푸쉬다운 - 라트익"
        elif slc_press == "가슴":
            return "추천 루틴 : 덤벨 풀오버 - 벤치프레스 - 인클 덤프 - 등등등"
        else:
            return "잘못된 입력입니다."
        
exercise_list = ["press","row","leg","arm"]
user_choice = input("루틴 추천을 받고싶은 운동 부위 :(press,row,leg,arm) : ").strip(" ")

if user_choice not in exercise_list :
    print("추천받을 수 없는 부위입니다.")
else:
    print(weight_rmd(user_choice))
