from tkinter import *
from tkinter import messagebox

# ── 초기 세팅 ────────────────────────────────────────
win = Tk()
win.title('자판기')
win.geometry('1200x600')

stored_pw = '1234'
admin_win = None
insert_money = 0
is_card_mode = False
# 카드모드 True면 카드모드실행

# ── 동전/지폐 재고 ───────────────────────────────────
coin_names = ['50원', '100원', '500원', '1000원', '5000원', '10000원']
coin_inventory = [10, 10, 10, 10, 10, 10]
"""두 리스트안의 값이 순서대로 일대일대응"""

# ── 음료 재고 ────────────────────────────────────────
drink_list = [
    {"drinkName": "아이시스8.0", "drinkInventory": 10, "drinkPrice": 800, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "ICIS8.0", "drinkInventory": 10, "drinkPrice": 800, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "더킹애플홀릭", "drinkInventory": 10, "drinkPrice": 1800, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "레몬워터", "drinkInventory": 10, "drinkPrice": 2000, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "레몬워터비타", "drinkInventory": 10, "drinkPrice": 1800, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "옥수수수염차", "drinkInventory": 10, "drinkPrice": 1800, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "옥수수수염차2", "drinkInventory": 10, "drinkPrice": 1800, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "황금보리", "drinkInventory": 10, "drinkPrice": 1800, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "트레비", "drinkInventory": 10, "drinkPrice": 1300, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "트레비2", "drinkInventory": 10, "drinkPrice": 1300, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "펩시제로", "drinkInventory": 10, "drinkPrice": 1100, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "펩시", "drinkInventory": 10, "drinkPrice": 1100, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "chilsungcider", "drinkInventory": 10, "drinkPrice": 1300, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "칠성사이다", "drinkInventory": 10, "drinkPrice": 1200, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "망고", "drinkInventory": 10, "drinkPrice": 1200, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "망고2", "drinkInventory": 10, "drinkPrice": 1300, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "립톤", "drinkInventory": 10, "drinkPrice": 1100, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "애플에이드", "drinkInventory": 10, "drinkPrice": 1100, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "사과에이드", "drinkInventory": 10, "drinkPrice": 1100, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "포도에이드", "drinkInventory": 10, "drinkPrice": 1100, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "비타파워", "drinkInventory": 10, "drinkPrice": 900, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "레쓰비", "drinkInventory": 10, "drinkPrice": 900, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "HOT6제로", "drinkInventory": 10, "drinkPrice": 1300, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "밀키스", "drinkInventory": 10, "drinkPrice": 1300, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "HOT6", "drinkInventory": 10, "drinkPrice": 1300, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "레쓰비카페타임", "drinkInventory": 10, "drinkPrice": 1200, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "게토레이", "drinkInventory": 10, "drinkPrice": 1000, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "게토레이2", "drinkInventory": 10, "drinkPrice": 1000, "button": None,
     "buttonState": "insufficientFunds"},
    {"drinkName": "코코팜", "drinkInventory": 10, "drinkPrice": 1000, "button": None, "buttonState": "insufficientFunds"},
    {"drinkName": "잔치집식혜", "drinkInventory": 10, "drinkPrice": 1000, "button": None,
     "buttonState": "insufficientFunds"},
]


# ── 잔돈 반환 계산 ───────────────────────────────────
def charge(return_money_amount):
    global coin_inventory
    result = {10000: 0, 5000: 0, 1000: 0, 500: 0, 100: 0, 50: 0}
    """result=금액을 거슬러주는 현금 갯수 받는 곳"""
    denominations = [
        (10000, coin_inventory[5]),
        (5000, coin_inventory[4]),
        (1000, coin_inventory[3]),
        (500, coin_inventory[2]),
        (100, coin_inventory[1]),
        (50, coin_inventory[0]),
    ]
    rest = return_money_amount
    '''rest=거슬러줘야 할 금액, 가독성을 위해'''
    for unit, stock in denominations:
        if rest <= 0:
            break
        usable = min(rest // unit, stock)
        '''갯수제한 내에서 단위로 줄 수 있는 최대 갯수 계산'''
        result[unit] = usable
        rest -= usable * unit
        '''돌려줘야할 돈에서 연산한 결과'''
    if rest > 0:
        messagebox.showwarning("잔돈 부족", f"{rest}원은 반환할 수 없습니다.")
    coin_inventory[5] -= result[10000]
    coin_inventory[4] -= result[5000]
    coin_inventory[3] -= result[1000]
    coin_inventory[2] -= result[500]
    coin_inventory[1] -= result[100]
    coin_inventory[0] -= result[50]
    return result


'''논리적인 부분생성은 AI한테 다소 의존한...'''


# ── 음료 버튼 클릭 ───────────────────────────────────
def click(drink):
    global insert_money, is_card_mode
    if is_card_mode:
        if drink["drinkInventory"] > 0:
            drink["drinkInventory"] -= 1
            messagebox.showinfo("구매 완료", f"{drink['drinkName']} 구매 완료!\n(카드 결제)")
            update_buttons_state()
    else:
        if insert_money >= drink["drinkPrice"] and drink["drinkInventory"] > 0:
            drink["drinkInventory"] -= 1
            insert_money -= drink["drinkPrice"]
            update_money_label()
            # 아래 정의돼있읍니다
            messagebox.showinfo("구매 완료", f"{drink['drinkName']} 구매 완료!\n잔액: {insert_money}원")
            update_buttons_state()


'''1.if로 카드결제가 진행될 때와 일반현금결제가 진행될 때를 나누었다.
   2.구매가 한번 이루어질때마다 버튼상태갱신 함수를 실행한다.
   3.당연한 말이지만 매개변수는 자리엔 들어가는 값에 따른 결과물이 달라질 때 넣는다.'''


# ── 버튼 상태 갱신 ───────────────────────────────────
def update_buttons_state():
    for drink in drink_list:
        if drink["button"] is None:
            continue
        if drink["drinkInventory"] <= 0:
            drink["button"].config(state="disabled", bg="#E30000")
            drink["buttonState"] = "soldOut"
        elif is_card_mode:
            drink["button"].config(state="normal", bg="#17F029")
            drink["buttonState"] = "canBuy"
        elif insert_money >= drink["drinkPrice"]:
            drink["button"].config(state="normal", bg="#17F029")
            drink["buttonState"] = "canBuy"
        else:
            drink["button"].config(state="disabled", bg="#3C3C44")
            drink["buttonState"] = "insufficientFunds"


# ── 동전 투입 ─────────────────────────────────────────
def add_coin(amount):
    global insert_money, is_card_mode
    if is_card_mode:
        messagebox.showwarning("알림", "카드 모드 중입니다.\n카드 모드를 종료 후 투입하세요.")
        return
    '''만약 그 반대로 현금결제모드라면 카드모드금지 코드는?'''
    insert_money += amount
    update_money_label()
    update_buttons_state()


# ── 현금 반환 ─────────────────────────────────────────
def return_money():
    global insert_money, is_card_mode
    if is_card_mode:
        messagebox.showwarning("알림", "카드 모드 중입니다.")
        return
    if insert_money == 0:
        messagebox.showinfo("반환", "반환할 금액이 없습니다.")
        return
    result = charge(insert_money)
    msg = "\n".join([f"{k}원 × {v}장" for k, v in result.items() if v > 0])
    messagebox.showinfo("반환", f"{insert_money}원 반환되었습니다.\n\n{msg}")
    insert_money = 0
    update_money_label()
    update_buttons_state()


# ── 카드 모드 전환 ────────────────────────────────────
def open_card():
    global is_card_mode
    if is_card_mode:
        is_card_mode = False
        card_btn.config(text="카드 결제", bg="#1A6FBF")
    else:
        is_card_mode = True
        card_btn.config(text="카드 해제", bg="#E30000")
    update_money_label()
    update_buttons_state()
    '''???'''


# ── 금액 표시 갱신 ───────────────────────────────────
def update_money_label():
    if is_card_mode:
        money_label.config(text="카드 결제 중", fg="#17F029")
    else:
        money_label.config(text=f"투입 금액: {insert_money}원", fg="white")


'''머니라벨은입력한금액표시란입니다...'''


# ── 음료 버튼 생성 ───────────────────────────────────
def create_drink_buttons():
    for index, drink in enumerate(drink_list):
        row = index // 10
        col = index % 10
        btn = Button(
            drink_frame,
            text=f"{drink['drinkName']}\n{drink['drinkPrice']}원",
            width=10,
            height=3,
            bg="#3C3C44",
            fg="white",
            state="disabled",
            command=lambda d=drink: click(d)
        )

        btn.grid(row=row, column=col, padx=2, pady=2)

        drink["button"] = btn

    # ── 관리자 비밀번호 창 ───────────────────────────────


def open_pw():
    pw_win = Toplevel()
    pw_win.title('비밀번호 입력')
    pw_win.geometry('300x200')
    pw_win.resizable(False, False)

    Label(pw_win, text='비밀번호 입력').pack()
    Entry1 = Entry(pw_win, show='*')
    Entry1.pack()

    def check_pw():
        if Entry1.get() == stored_pw:
            open_admin_menu()
            pw_win.destroy()
        else:
            messagebox.showerror('오류', '비밀번호가 틀렸습니다')

    Button(pw_win, text='확인', command=check_pw).pack()


# ── 관리자 메인창 ────────────────────────────────────
def open_admin_menu():
    global admin_win
    admin_win = Toplevel()
    admin_win.title('관리자 모드')
    admin_win.geometry('350x300')
    admin_win.resizable(False, False)

    Label(admin_win, text='관리자 모드', font=('맑은고딕', 20, 'bold')).pack()
    Button(admin_win, text='자판기 내 음료 정보확인', width=25, command=show_drink_info).pack()
    Button(admin_win, text='재고관리', width=25, command=manage_drink_inventory).pack()
    Button(admin_win, text='동전/지폐 확인', width=25, command=show_coin_inventory).pack()
    Button(admin_win, text='나가기', width=25, command=admin_win.destroy).pack()


# ── 동전/지폐 재고 확인 ──────────────────────────────
def show_coin_inventory():
    coin_win = Toplevel()
    coin_win.title("동전/지폐 재고")
    coin_win.geometry("500x500")

    Label(coin_win, text='동전/지폐 재고').pack()

    coins = [(name, coin_inventory[i]) for i, name in enumerate(coin_names)]
    for name, number in coins:
        Label(coin_win, text=f'{name} : {number}장').pack()
    '''깔끔한 리스트 제조기를 이용->내용이 다르고 연관된 값을 처리하는 법'''
    entry = []
    for i, (name, _) in enumerate(coins):
        f = Frame(coin_win)
        f.pack()
        Label(f, text=name, width=10, anchor='w').pack(side='left')
        var = IntVar(value=0)
        Entry(f, textvariable=var, width=5).pack(side='left')
        Label(f, text='장 추가').pack(side='left')
        entry.append((i, var))

    def restock_coin():
        for i, var in entry:
            coin_inventory[i] += var.get()
        messagebox.showinfo('완료', '동전/지폐 재고가 성공적으로 추가되었습니다')
        coin_win.destroy()
        admin_win.lift()
        admin_win.focus_force()

    Button(coin_win, text='재고 추가', command=restock_coin).pack()


# ── 음료 재고 관리 ───────────────────────────────────
def manage_drink_inventory():
    drink_win = Toplevel()
    drink_win.title("음료 재고 관리")
    drink_win.geometry("500x600")

    Label(drink_win, text='음료 재고 관리').pack()

    entries = []
    for i, drink in enumerate(drink_list):
        f = Frame(drink_win)
        f.pack()
        Label(f, text=f"{drink['drinkName']} ({drink['drinkPrice']}원)", width=16, anchor='w').pack(side='left')
        Label(f, text=f"현재: {drink['drinkInventory']}개", width=10).pack(side='left')
        var = IntVar(value=0)
        Entry(f, textvariable=var, width=5).pack(side='left')
        Label(f, text='개 추가').pack(side='left')
        entries.append((i, var))

    def restock():
        for i, var in entries:
            drink_list[i]["drinkInventory"] += var.get()
        messagebox.showinfo('완료', '재고가 성공적으로 추가되었습니다')
        drink_win.destroy()
        admin_win.lift()
        admin_win.focus_force()

    Button(drink_win, text='재고 추가', command=restock).pack()


# ── 음료 정보 확인 ───────────────────────────────────
def show_drink_info():
    info_win = Toplevel()
    info_win.title('음료 정보')
    info_win.geometry('400x600')

    Label(info_win, text='음료 정보').pack()
    for drink in drink_list:
        Label(info_win, text=f"{drink['drinkName']} - {drink['drinkPrice']}원, 재고: {drink['drinkInventory']}개").pack()
    Button(info_win, text='닫기', command=info_win.destroy).pack()


# ── 메인 화면 레이아웃 ───────────────────────────────
drink_frame = Frame(win, bg="#2B2B2B")
drink_frame.pack(side="left", padx=10, pady=10)

side_frame = Frame(win, bg="#2B2B2B")
side_frame.pack(side="right", padx=10, pady=10)

money_label = Label(side_frame, text="투입 금액: 0원", font=('맑은고딕', 14), bg="#2B2B2B", fg="white")
money_label.pack(pady=10)

for amount in [50, 100, 500, 1000, 5000, 10000]:
    Button(
        side_frame,
        text=f"{amount}원 투입",
        width=15,
        bg="#3C3C44",
        fg="white",
        command=lambda a=amount: add_coin(a)
    ).pack(pady=2)

Button(side_frame, text="반환", width=15, bg="#E30000", fg="white", command=return_money).pack(pady=5)

card_btn = Button(side_frame, text="카드 결제", width=15, bg="#1A6FBF", fg="white", command=open_card)
card_btn.pack(pady=2)

Button(side_frame, text="관리자 메뉴", width=15, bg="#555555", fg="white", command=open_pw).pack(pady=5)

# ── 실행 ─────────────────────────────────────────────
create_drink_buttons()
update_buttons_state()

win.mainloop()