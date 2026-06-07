import math
import tkinter as tk

WIDTH = 600
HEIGHT = 500

def draw_datang_background(canvas):
    # 夜色背景（大唐不夜城风格的简化绘制）
    canvas.create_rectangle(0, 0, WIDTH, HEIGHT, fill="#071428", outline="")
    # 月亮
    canvas.create_oval(WIDTH - 140, 30, WIDTH - 40, 130, fill="#f7f3c6", outline="")
    # 星光点缀
    import random
    for i in range(40):
        x = random.randint(20, WIDTH - 20)
        y = random.randint(20, HEIGHT // 3)
        r = random.randint(1, 3)
        canvas.create_oval(x - r, y - r, x + r, y + r, fill="#ffe9a8", outline="")

    # 大唐楼阁剪影（简化版）
    def pagoda(x, base_y, scale=1.0):
        h = int(40 * scale)
        w = int(140 * scale)
        canvas.create_rectangle(x - w//2, base_y - h, x + w//2, base_y, fill="#0d0b10", outline="")
        for i in range(3):
            level_w = w - i * int(30 * scale)
            y0 = base_y - h - i * int(18 * scale)
            canvas.create_polygon(
                x, y0 - int(12 * scale),
                x - level_w//2, y0, x + level_w//2, y0,
                fill="#0d0b10", outline="")

    pagoda(100, HEIGHT - 140, 1.0)
    pagoda(260, HEIGHT - 160, 1.2)
    pagoda(420, HEIGHT - 150, 0.9)
    pagoda(560, HEIGHT - 170, 1.1)

    # 红灯笼串与路灯
    for i in range(6):
        lx = 60 + i * 90
        ly = HEIGHT - 220
        canvas.create_line(lx, ly - 40, lx, ly, fill="#422", width=2)
        canvas.create_oval(lx - 12, ly - 30, lx + 12, ly - 6, fill="#e83b3b", outline="")
        canvas.create_oval(lx - 6, ly - 24, lx + 6, ly - 12, fill="#ffd86b", outline="")

    # 地面
    canvas.create_rectangle(0, HEIGHT - 80, WIDTH, HEIGHT, fill="#071428", outline="")


class DancingPeppa:
    def __init__(self, canvas, center_x=WIDTH // 2, center_y=HEIGHT // 2 + 50, scale=1.0, phase_offset=0):
        self.canvas = canvas
        self.center_x = center_x
        self.center_y = center_y
        self.scale = scale
        self.phase = phase_offset
        self.body_parts = {}
        self.running = False
        self.animate_job = None
        self.create_body()

    def s(self, value):
        return int(value * self.scale)

    def create_body(self):
        self.body_parts['body'] = self.canvas.create_oval(self.center_x - self.s(50), self.center_y - self.s(80),
                                                          self.center_x + self.s(50), self.center_y + self.s(40),
                                                          fill='#ff8da1', outline='black', width=self.s(2))
        self.body_parts['head'] = self.canvas.create_oval(self.center_x - self.s(45), self.center_y - self.s(170),
                                                          self.center_x + self.s(45), self.center_y - self.s(110),
                                                          fill='#fdd7b0', outline='black', width=self.s(2))
        self.body_parts['ear_left'] = self.canvas.create_oval(self.center_x - self.s(45), self.center_y - self.s(190),
                                                               self.center_x - self.s(25), self.center_y - self.s(175),
                                                               fill='#fdd7b0', outline='black', width=self.s(2))
        self.body_parts['ear_right'] = self.canvas.create_oval(self.center_x + self.s(25), self.center_y - self.s(190),
                                                                self.center_x + self.s(45), self.center_y - self.s(175),
                                                                fill='#fdd7b0', outline='black', width=self.s(2))
        self.body_parts['snout'] = self.canvas.create_oval(self.center_x - self.s(20), self.center_y - self.s(145),
                                                            self.center_x + self.s(30), self.center_y - self.s(120),
                                                            fill='#fdd7b0', outline='black', width=self.s(2))
        self.body_parts['eye'] = self.canvas.create_oval(self.center_x - self.s(10), self.center_y - self.s(160),
                                                          self.center_x, self.center_y - self.s(150),
                                                          fill='white', outline='black', width=self.s(1))
        self.body_parts['pupil'] = self.canvas.create_oval(self.center_x - self.s(6), self.center_y - self.s(156),
                                                             self.center_x - self.s(2), self.center_y - self.s(152),
                                                             fill='black')
        self.body_parts['cheek'] = self.canvas.create_oval(self.center_x + self.s(10), self.center_y - self.s(135),
                                                            self.center_x + self.s(28), self.center_y - self.s(120),
                                                            fill='#ff7f7f', outline='')
        self.body_parts['smile'] = self.canvas.create_arc(self.center_x - self.s(20), self.center_y - self.s(130),
                                                            self.center_x + self.s(20), self.center_y - self.s(110),
                                                            start=180, extent=180, style='arc', width=self.s(3))
        self.body_parts['left_arm'] = self.canvas.create_line(self.center_x - self.s(25), self.center_y - self.s(80),
                                                               self.center_x - self.s(80), self.center_y - self.s(40),
                                                               fill='black', width=self.s(8))
        self.body_parts['right_arm'] = self.canvas.create_line(self.center_x + self.s(25), self.center_y - self.s(80),
                                                                self.center_x + self.s(80), self.center_y - self.s(40),
                                                                fill='black', width=self.s(8))
        self.body_parts['left_leg'] = self.canvas.create_line(self.center_x - self.s(20), self.center_y + self.s(40),
                                                               self.center_x - self.s(40), self.center_y + self.s(110),
                                                               fill='black', width=self.s(8))
        self.body_parts['right_leg'] = self.canvas.create_line(self.center_x + self.s(20), self.center_y + self.s(40),
                                                                self.center_x + self.s(40), self.center_y + self.s(110),
                                                                fill='black', width=self.s(8))
        self.body_parts['left_foot'] = self.canvas.create_oval(self.center_x - self.s(50), self.center_y + self.s(105),
                                                               self.center_x - self.s(30), self.center_y + self.s(115),
                                                               fill='#654321', outline='')
        self.body_parts['right_foot'] = self.canvas.create_oval(self.center_x + self.s(30), self.center_y + self.s(105),
                                                                self.center_x + self.s(50), self.center_y + self.s(115),
                                                                fill='#654321', outline='')
        self.body_parts['tail'] = self.canvas.create_line(self.center_x + self.s(45), self.center_y - self.s(20),
                                                           self.center_x + self.s(75), self.center_y - self.s(40),
                                                           fill='black', width=self.s(4))

    def animate(self):
        if not self.running:
            return
        pose = self.phase % 6
        self.apply_pose(pose)
        self.phase += 1
        self.animate_job = self.canvas.after(300, self.animate)

    def start(self):
        if self.running:
            return
        self.running = True
        self.animate()

    def stop(self):
        self.running = False
        if self.animate_job is not None:
            self.canvas.after_cancel(self.animate_job)
            self.animate_job = None

    def apply_pose(self, pose):
        offset = self.s(10) if pose % 2 == 0 else self.s(-10)
        head_x = self.center_x + offset
        body_x = self.center_x + offset // 2
        tail_offset = self.s(5) if pose % 3 == 0 else self.s(-5)

        self.canvas.coords(self.body_parts['body'], body_x - self.s(50), self.center_y - self.s(80),
                           body_x + self.s(50), self.center_y + self.s(40))
        self.canvas.coords(self.body_parts['head'], head_x - self.s(45), self.center_y - self.s(170),
                           head_x + self.s(45), self.center_y - self.s(110))
        self.canvas.coords(self.body_parts['ear_left'], head_x - self.s(45), self.center_y - self.s(190),
                           head_x - self.s(25), self.center_y - self.s(175))
        self.canvas.coords(self.body_parts['ear_right'], head_x + self.s(25), self.center_y - self.s(190),
                           head_x + self.s(45), self.center_y - self.s(175))
        self.canvas.coords(self.body_parts['snout'], head_x - self.s(20), self.center_y - self.s(145),
                           head_x + self.s(30), self.center_y - self.s(120))
        self.canvas.coords(self.body_parts['eye'], head_x - self.s(10), self.center_y - self.s(160),
                           head_x, self.center_y - self.s(150))
        self.canvas.coords(self.body_parts['pupil'], head_x - self.s(6), self.center_y - self.s(156),
                           head_x - self.s(2), self.center_y - self.s(152))
        self.canvas.coords(self.body_parts['cheek'], head_x + self.s(10), self.center_y - self.s(135),
                           head_x + self.s(28), self.center_y - self.s(120))
        self.canvas.coords(self.body_parts['smile'], head_x - self.s(20), self.center_y - self.s(130),
                           head_x + self.s(20), self.center_y - self.s(110))

        if pose == 0:
            left_arm_end = (body_x - self.s(80), self.center_y - self.s(40))
            right_arm_end = (body_x + self.s(80), self.center_y - self.s(40))
            left_leg_end = (body_x - self.s(40), self.center_y + self.s(110))
            right_leg_end = (body_x + self.s(40), self.center_y + self.s(110))
        elif pose == 1:
            left_arm_end = (body_x - self.s(100), self.center_y - self.s(70))
            right_arm_end = (body_x + self.s(70), self.center_y - self.s(30))
            left_leg_end = (body_x - self.s(30), self.center_y + self.s(90))
            right_leg_end = (body_x + self.s(50), self.center_y + self.s(120))
        elif pose == 2:
            left_arm_end = (body_x - self.s(40), self.center_y - self.s(20))
            right_arm_end = (body_x + self.s(100), self.center_y - self.s(80))
            left_leg_end = (body_x - self.s(50), self.center_y + self.s(120))
            right_leg_end = (body_x + self.s(30), self.center_y + self.s(95))
        elif pose == 3:
            left_arm_end = (body_x - self.s(80), self.center_y - self.s(20))
            right_arm_end = (body_x + self.s(80), self.center_y - self.s(20))
            left_leg_end = (body_x - self.s(20), self.center_y + self.s(100))
            right_leg_end = (body_x + self.s(20), self.center_y + self.s(100))
        elif pose == 4:
            left_arm_end = (body_x - self.s(100), self.center_y - self.s(30))
            right_arm_end = (body_x + self.s(70), self.center_y - self.s(40))
            left_leg_end = (body_x - self.s(45), self.center_y + self.s(115))
            right_leg_end = (body_x + self.s(45), self.center_y + self.s(105))
        else:
            left_arm_end = (body_x - self.s(60), self.center_y - self.s(80))
            right_arm_end = (body_x + self.s(100), self.center_y - self.s(70))
            left_leg_end = (body_x - self.s(40), self.center_y + self.s(105))
            right_leg_end = (body_x + self.s(60), self.center_y + self.s(115))

        self.canvas.coords(self.body_parts['left_arm'], body_x - self.s(25), self.center_y - self.s(80),
                           left_arm_end[0], left_arm_end[1])
        self.canvas.coords(self.body_parts['right_arm'], body_x + self.s(25), self.center_y - self.s(80),
                           right_arm_end[0], right_arm_end[1])
        self.canvas.coords(self.body_parts['left_leg'], body_x - self.s(20), self.center_y + self.s(40),
                           left_leg_end[0], left_leg_end[1])
        self.canvas.coords(self.body_parts['right_leg'], body_x + self.s(20), self.center_y + self.s(40),
                           right_leg_end[0], right_leg_end[1])
        self.canvas.coords(self.body_parts['left_foot'], left_leg_end[0] - self.s(10), left_leg_end[1] - self.s(5),
                           left_leg_end[0] + self.s(10), left_leg_end[1] + self.s(5))
        self.canvas.coords(self.body_parts['right_foot'], right_leg_end[0] - self.s(10), right_leg_end[1] - self.s(5),
                           right_leg_end[0] + self.s(10), right_leg_end[1] + self.s(5))
        self.canvas.coords(self.body_parts['tail'], body_x + self.s(45), self.center_y - self.s(20),
                           body_x + self.s(75) + tail_offset, self.center_y - self.s(40))


def main():
    root = tk.Tk()
    root.title('小猪佩奇跳舞 - 大唐不夜城')
    canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg='#071428', highlightthickness=0)
    canvas.pack()
    draw_datang_background(canvas)
    text = canvas.create_text(WIDTH//2, 30, text='按开始按钮，让小猪佩奇和朋友一起跳舞', fill='white', font=('Arial', 20, 'bold'))
    dancer_center = DancingPeppa(canvas, WIDTH // 2, HEIGHT // 2 + 40, scale=1.0, phase_offset=0)
    dancer_left = DancingPeppa(canvas, WIDTH // 4, HEIGHT // 2 + 70, scale=0.75, phase_offset=1)
    dancer_right = DancingPeppa(canvas, WIDTH * 3 // 4, HEIGHT // 2 + 70, scale=0.75, phase_offset=2)
    controls = tk.Frame(root, bg='#071428')
    controls.pack(pady=10)

    def start_all():
        dancer_center.start()
        dancer_left.start()
        dancer_right.start()

    def stop_all():
        dancer_center.stop()
        dancer_left.stop()
        dancer_right.stop()

    start_button = tk.Button(controls, text='开始', command=start_all, width=10)
    start_button.pack(side='left', padx=10)
    stop_button = tk.Button(controls, text='停止', command=stop_all, width=10)
    stop_button.pack(side='left', padx=10)
    root.mainloop()

if __name__ == '__main__':
    main()
