   import curses
    import random

    
    def spawn_apple(snake, height, width):
        """Pick a random (y, x) cell inside the box that is not on the snake."""
        while True:
            y = random.randint(1, height - 2)
            x = random.randint(1, width - 2)
            if (y, x) not in snake:
                return (y, x)


    def play(stdscr):
        # --- 1. Setup ---
        curses.curs_set(0)  # Hide the blinking cursor
        stdscr.keypad(True)

        term_h, term_w = stdscr.getmaxyx()
        height = min(20, term_h - 3)
        width = min(40, term_w - 2)
        if height < 10 or width < 22:
            stdscr.addstr(0, 0, "Terminal too small! Resize to >= 24x13."[: max(1, term_w - 1)])
            stdscr.refresh()
            stdscr.getch()
            return False

		# Optional colors (if your terminal supports them)
        has_colors = curses.has_colors()
        if has_colors:
            curses.start_color()
            curses.use_default_colors()
            curses.init_pair(1, curses.COLOR_GREEN, -1)   # Snake
            curses.init_pair(2, curses.COLOR_RED, -1)     # Apple
            curses.init_pair(3, curses.COLOR_YELLOW, -1)  # HUD text

        # --- 2. Game state (lists, tuples, dicts) ---
        start_y = height // 2
        start_x = width // 2
        snake = [
            (start_y, start_x),      # Head (index 0)
            (start_y, start_x - 1),  # Body
            (start_y, start_x - 2),  # Tail (index -1)
        ]

  	# Map keys -> (dy, dx) movement steps
        directions = {
            curses.KEY_UP: (-1, 0),
            curses.KEY_DOWN: (1, 0),
            curses.KEY_LEFT: (0, -1),
            curses.KEY_RIGHT: (0, 1),
            ord("w"): (-1, 0),
            ord("s"): (1, 0),
            ord("a"): (0, -1),
            ord("d"): (0, 1),
        }
    
        dy, dx = (0, 1)  # Start moving right
        apple = spawn_apple(snake, height, width)
        score = 0
        delay_ms = 130   # Lower = faster snake

		# Create a bordered game window below row 0 (reserved for score)
        win = curses.newwin(height, width, 1, 0)
        win.keypad(True)

        # --- 3. Main game loop ---
        while True:
            # Wait up to delay_ms milliseconds for a key press
            win.timeout(delay_ms)
            key = win.getch()

            if key in (ord("q"), ord("Q")):
                return False

            if key in (ord("W"), ord("A"), ord("S"), ord("D")):
                key = ord(chr(key).lower())

            if key in directions:
    		new_dy, new_dx = directions[key]
			# Block instant 180-degree turns into yourself
                if (new_dy, new_dx) != (-dy, -dx):
                    dy, dx = new_dy, new_dx

            # Move head forward by 1 cell
            head_y, head_x = snake[0]
            new_head = (head_y + dy, head_x + dx)

            # Check wall and self collisions
            hit_wall = (
                new_head[0] == 0
                or new_head[0] == height - 1
                or new_head[1] == 0
                or new_head[1] == width - 1
            )
            ate_apple = new_head == apple
            body_to_check = snake if ate_apple else snake[:-1]
            hit_self = new_head in body_to_check
    
            if hit_wall or hit_self:
                break
    
            # Add new head at the front of the list
            snake.insert(0, new_head)
    
            if ate_apple:
                score += 10
                delay_ms = max(55, delay_ms - 5)  # Speed up slightly
                if len(snake) >= (height - 2) * (width - 2):
                    break
                apple = spawn_apple(snake, height, width)
            else:
                # Drop the tail so the snake keeps the same length
                snake.pop()
    
            # --- 4. Draw the frame ---
            stdscr.erase()
            hud = f"Score: {score} | Arrows/WASD | Q: Quit"
            stdscr.addstr(0, 0, hud[: term_w - 1], curses.color_pair(3) if has_colors else 0)
            stdscr.noutrefresh()
    
            win.erase()
            win.box()
    
            # Draw apple
            ay, ax = apple
            apple_attr = (curses.color_pair(2) if has_colors else 0) | curses.A_BOLD
            win.addch(ay, ax, "@", apple_attr)
    
            # Draw snake ('O' = head, 'o' = body)
            for i, (y, x) in enumerate(snake):
                char = "O" if i == 0 else "o"
                attr = curses.color_pair(1) if has_colors else 0
                if i == 0:
                    attr |= curses.A_BOLD
                win.addch(y, x, char, attr)
    
            win.noutrefresh()
            curses.doupdate()
    
        # --- 5. Game over screen ---
        win.timeout(-1)  # Wait forever for R or Q
        won = len(snake) >= (height - 2) * (width - 2)
        msg1 = "YOU WIN!" if won else "GAME OVER"
        msg2 = f"Score: {score}"
        msg3 = "R: Restart  Q: Quit"
    
        cy = height // 2
        win.addstr(cy - 1, max(1, (width - len(msg1)) // 2), msg1, curses.A_BOLD)
        win.addstr(cy, max(1, (width - len(msg2)) // 2), msg2)
        win.addstr(cy + 1, max(1, (width - len(msg3)) // 2), msg3)
        win.refresh()
    
        while True:
            key = win.getch()
            if key in (ord("r"), ord("R")):
                return True
            if key in (ord("q"), ord("Q")):
                return False


    def main(stdscr):
        while play(stdscr):
            pass


    if __name__ == "__main__":
        try:
            curses.wrapper(main)
        except KeyboardInterrupt:
            pass



































