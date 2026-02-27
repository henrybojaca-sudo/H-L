from Cds_Mundo import data
import random
try:
    from art import logo, vs
except Exception:
    logo = "=== CDS GAME ==="
    vs = "VS"
W = 64
# ---------- Colores ANSI ----------
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"
def bar(ch="=", n=W):
    return ch * n
def title(text):
    print(bar())
    print(text.center(W))
    print(bar())
def panel(header, lines):
    print("\n" + "+" + "-"*(W-2) + "+")
    print("|" + header.center(W-2) + "|")
    print("+" + "-"*(W-2) + "+")
    for line in lines:
        print("| " + line.ljust(W-4) + " |")
    print("+" + "-"*(W-2) + "+\n")
def wait():
    input("Presiona ENTER para continuar...")
def get_random_account(exclude=None):
    if exclude is None:
        return random.choice(data)
    options = [x for x in data if x != exclude]
    if not options:
        raise ValueError("Se necesitan al menos 2 países diferentes en 'data'.")
    return random.choice(options)
def format_data(account):
    return str(account.get("pais", "SIN_NOMBRE"))
def get_guess():
    while True:
        guess = input("¿Qué país tiene MAYOR riesgo? (A/B): ").strip().lower()
        if guess in ("a", "b"):
            return guess
        print("Entrada inválida. Escribe solo A o B.\n")
def check_answer(guess, a_cds, b_cds):
    # empate => B
    return (guess == "a" and a_cds > b_cds) or (guess == "b" and b_cds >= a_cds)
def pick_winner(a_name, a_cds, b_name, b_cds):
    if a_cds > b_cds:
        return ("A", a_name, a_cds)
    else:
        return ("B", b_name, b_cds)
def play_one_game():
    if not isinstance(data, list) or len(data) < 2:
        raise ValueError("`data` debe ser una lista con al menos 2 países.")
    score = 0
    account_a = get_random_account()
    account_b = get_random_account(exclude=account_a)
    while True:
        a_name = format_data(account_a)
        b_name = format_data(account_b)
        a_cds = float(account_a["cds"])
        b_cds = float(account_b["cds"])
        title("CDS GAME")
        print(logo)
        print(bar("-"))
        print(("SCORE: " + str(score)).center(W))
        print(bar("-"))
        print("A: " + a_name)
        print(vs)
        print("B: " + b_name)
        print(bar("-"))
        guess = get_guess()
        is_correct = check_answer(guess, a_cds, b_cds)
        if is_correct:
            score += 1
            panel(GREEN + "✅ CORRECTO" + RESET, [
                f"Nuevo SCORE: {score}",
                "Sigue jugando..."
            ])
            wait()
            account_a = account_b
            account_b = get_random_account(exclude=account_a)
        else:
            correct_letter, correct_name, correct_cds = pick_winner(a_name, a_cds, b_name, b_cds)
            chosen = "A" if guess == "a" else "B"
            panel(RED + "❌ PERDISTE" + RESET, [
                f"Tu elección: {chosen} | Respuesta correcta: {correct_letter}",
                f"Ganador real: {correct_name} (CDS: {correct_cds})",
                f"{a_name} (A) CDS: {a_cds}",
                f"{b_name} (B) CDS: {b_cds}",
                f"SCORE FINAL: {score}",
                "",
                "Esta partida terminó.",
                "Para continuar debes empezar un nuevo juego."
            ])
            wait()
            return   # termina la partida actual
def ask_replay():
    while True:
        again = input("Presiona ENTER para empezar un nuevo juego o escribe 'n' para salir: ").strip().lower()
        if again == "" or again == "n":
            return again == ""
        print("Entrada inválida. Presiona ENTER o escribe 'n'.")
def main():
    while True:
        play_one_game()
        if not ask_replay():
            title("SALIENDO")
            print("Gracias por jugar.")
            break
if __name__ == "__main__":
    main()
