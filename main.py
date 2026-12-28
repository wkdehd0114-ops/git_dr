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
    if select == "row" :
        slc_row = input("두께 중심인가요? , 넓이 중심인가요? - '두께' 또는 '넓이'로 입력 :").strip(" ")
        if slc_row == "두께" :
            return "추천 루틴 : 덤벨 풀오버 - 인클벤치투암덤벨로우 - 티바로우 - 하이로우 - 시티드로우 - 인클 덤벨컬 - 케이블해머컬"
        elif slc_row == "넓이" : 
            return "추천 루틴 : 덤벨 풀오버 - 암풀다운 - 풀업 - 렛풀다운 - 뉴트럴그립 하이로우 - 인클 덤벨컬 - 케이블해머컬"
        else:
            return "잘못된 입력입니다."
    if select == "leg" :
        slc_leg = input("앞다리 중심인가요? 뒷다리 중심인가요? - '앞다리' 또는 '뒷다리'로 입력 : ").strip(" ")
        if slc_leg == "앞다리" :
            return "추천 루틴 : 아웃/이너 타이 - 스쿼트 - 핵스쿼트 - 레그 익스텐션"
        elif slc_leg =="뒷다리" :
            return "추천 루틴 : 아웃/이너 타이 - 루마니안데드 - 데드 - 레그 컬"
        else:
            return "잘못된 입력입니다."
        
    if select == "arm" :
        slc_arm = input("삼두 중심인가요? 이두 중심인가요? - '삼두' 또는 '이두'로 입력 : ").strip(" ")
        if slc_arm == "삼두" :
            return "추천 루틴 : 푸쉬다운 - 라트익&리버스컬 - 클로즈그립 벤치 - 인클 덤벨컬 - 케이블 해머컬"
        elif slc_arm =="이두" :
            return "추천 루틴 : 인클 덤벨컬 - 라트익&이지바컬 - 케이블 해머컬&푸쉬다운 - 원암 케이블컬"
        else:
            return "잘못된 입력입니다."
#추천 루틴 작업 끝

exercise_list = ["press","row","leg","arm"]
user_choice = input("루틴 추천을 받고싶은 운동 부위 :(press,row,leg,arm) : ").strip(" ")

if user_choice not in exercise_list :
    print("추천받을 수 없는 부위입니다.")
else:
    print(weight_rmd(user_choice))
