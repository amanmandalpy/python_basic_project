import curses, random, time

FISH = [("><>", "<><"), ("><(((º>", "<º)))><"), ("}-<", ">-{")]

class Fish:
    def __init__(self, h, w):
        self.right = random.choice([True, False])
        self.sprite = random.choice(FISH)
        self.y = random.randint(1, h - 4)
        self.x = random.randint(0, w - 10)
        self.speed = random.choice([1, 1, 2])

    def move(self, w, food):
        if food:  # chase nearest food
            fx, fy = min(food, key=lambda f: abs(f[0]-self.x) + abs(f[1]-self.y))
            self.right = fx > self.x
            self.y += (fy > self.y) - (fy < self.y)
        self.x += self.speed if self.right else -self.speed
        if self.x < 0 or self.x > w - 10:
            self.right = not self.right

    def draw(self, scr):
        s = self.sprite[0 if self.right else 1]
        try: scr.addstr(self.y, max(0, self.x), s, curses.color_pair(1))
        except curses.error: pass

def main(scr):
    curses.curs_set(0); scr.nodelay(True)
    curses.start_color(); curses.init_pair(1, curses.COLOR_YELLOW, 0)
    curses.init_pair(2, curses.COLOR_CYAN, 0)
    h, w = scr.getmaxyx()
    fish = [Fish(h, w) for _ in range(6)]
    bubbles, food = [], []
    while True:
        k = scr.getch()
        if k == ord('q'): break
        if k == ord(' '):
            food += [(random.randint(5, w-5), 1) for _ in range(5)]
        if random.random() < 0.15:
            bubbles.append([random.randint(0, w-2), h-2])
        scr.erase()
        for b in bubbles:
            b[1] -= 1
            try: scr.addstr(b[1], b[0], "o", curses.color_pair(2))
            except curses.error: pass
        bubbles = [b for b in bubbles if b[1] > 0]
        for i, (x, y) in enumerate(food):
            try: scr.addstr(y, x, "*")
            except curses.error: pass
            food[i] = (x, y + 1)
        for f in fish:
            f.move(w, food); f.draw(scr)
        food = [f for f in food if f[1] < h - 2 and
                not any(abs(f[0]-fi.x) < 3 and fi.y == f[1] for fi in fish)]
        scr.addstr(h-1, 0, "SPACE = feed | q = quit")
        scr.refresh(); time.sleep(0.1)

curses.wrapper(main)
