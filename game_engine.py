"""
Fruit Slot — рушій гри.
Спін: випадкові стартові позиції по барабанах → сітка 3×5.
Перевірка виграшів: 5 ліній, paytable, особливості символів 8 (adjacent) та 9 (scatter).
"""
import random
from game_config import (
    REELS,
    REEL_LENGTHS,
    PAYTABLE,
    ADJACENT_ONLY_SYMBOL,
    ANY_POSITION_SYMBOL,
    ROWS,
    COLS,
    WIN_LINES,
    SYMBOL_NAMES,
)


def spin():
    """Повертає сітку 3×5: grid[row][col] = symbol_id (1-9)."""
    grid = []
    for col in range(COLS):
        reel = REELS[col]
        length = len(reel)
        start = random.randint(0, length - 1) if length else 0
        column_symbols = [
            reel[(start + row) % length]
            for row in range(ROWS)
        ]
        grid.append(column_symbols)
    # grid[col][row] -> перетворюємо в grid[row][col] для зручності
    return [[grid[col][row] for col in range(COLS)] for row in range(ROWS)]


def get_line_symbols(grid, line_index):
    """Повертає список символів на лінії (5 позицій)."""
    line = WIN_LINES[line_index]
    return [grid[line[col]][col] for col in range(COLS)]


def count_leading(symbols, symbol_id):
    """Кількість однакових symbol_id з початку лінії (зліва направо)."""
    n = 0
    for s in symbols:
        if s == symbol_id:
            n += 1
        else:
            break
    return n


def count_adjacent(symbols, symbol_id):
    """Найдовша серія сусідніх symbol_id (без розривів)."""
    best = 0
    cur = 0
    for s in symbols:
        if s == symbol_id:
            cur += 1
            best = max(best, cur)
        else:
            cur = 0
    return best


def count_any(symbols, symbol_id):
    """Кількість symbol_id на лінії (будь-які позиції)."""
    return sum(1 for s in symbols if s == symbol_id)


def evaluate_line(symbols):
    """
    Повертає (win_amount, description) для однієї лінії.
    На одній лінії враховується один найкращий виграш (найбільша сума).
    """
    best_win = 0
    best_desc = None

    # 1) Scatter (symbol 9) — рахується по всій лінії
    star_count = count_any(symbols, ANY_POSITION_SYMBOL)
    if star_count >= 2:
        mul = PAYTABLE[ANY_POSITION_SYMBOL].get(star_count, 0)
        if mul and mul > best_win:
            best_win = mul
            best_desc = f"star x{star_count} = {mul}"

    # 2) Символ 8 (7) — тільки сусідні
    adj_count = count_adjacent(symbols, ADJACENT_ONLY_SYMBOL)
    if adj_count >= 3:
        mul = PAYTABLE[ADJACENT_ONLY_SYMBOL].get(adj_count, 0)
        if mul and mul > best_win:
            best_win = mul
            best_desc = f"7 adjacent x{adj_count} = {mul}"

    # 3) Звичайні символи 1–7 — зліва направо
    for sym_id in range(1, 8):
        if sym_id == ADJACENT_ONLY_SYMBOL:
            continue
        n = count_leading(symbols, sym_id)
        if n >= 3:
            mul = PAYTABLE[sym_id].get(n, 0)
            if mul and mul > best_win:
                best_win = mul
                best_desc = f"{SYMBOL_NAMES.get(sym_id, sym_id)} x{n} = {mul}"

    return best_win, best_desc


def evaluate_grid(grid, bet_per_line=1):
    """
    Оцінює всі 5 ліній. bet_per_line — ставка на лінію (множитель виплати).
    Повертає total_win, list of (line_index, win, description).
    """
    total = 0
    results = []
    for line_idx in range(len(WIN_LINES)):
        symbols = get_line_symbols(grid, line_idx)
        win, desc = evaluate_line(symbols)
        if win > 0:
            total += win * bet_per_line
            results.append((line_idx, win * bet_per_line, desc))
    return total, results


def run_spin(bet_per_line=1):
    """Один спін: повертає grid, total_win, win_details."""
    grid = spin()
    total_win, details = evaluate_grid(grid, bet_per_line)
    return grid, total_win, details


if __name__ == "__main__":
    random.seed(42)
    grid, total, details = run_spin(bet_per_line=1)
    print("Grid (row=0 top, row=2 bottom):")
    for row in grid:
        print(" ", [SYMBOL_NAMES.get(s, s) for s in row])
    print("Total win:", total)
    for line_idx, win, desc in details:
        print(f"  Line {line_idx}: {desc} -> {win}")
