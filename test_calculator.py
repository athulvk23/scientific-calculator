import pytest

import scientific_calculator as calc


@pytest.mark.parametrize("expression, expected", [
    ("2+3×4", 14), ("5!", 120), ("3!+4!", 30), ("(2+3)!", 120), ("√9", 3), ("√(16)", 4),
    ("sin(π÷2)", 1), ("log(1000)", 3), ("ln(e)", 1), ("2^10", 1024),
])
def test_expressions(expression, expected):
    assert calc.safe_eval(expression) == pytest.approx(expected)


@pytest.mark.parametrize("expression", ["1÷0", "2+", "open('x')"])
def test_bad_expressions(expression):
    assert str(calc.safe_eval(expression)).startswith("Error")


def test_buttons_and_typing():
    app = calc.Calculator()
    try:
        buttons = {w["text"]: w for w in app.winfo_children() if w.winfo_class() == "TButton"}
        for text in ("7", "×", "6", "="):
            buttons[text].invoke()
        assert app.display_var.get() == "42"
        assert app.history == ["7×6 = 42"]
        buttons["⌫"].invoke()
        assert app.display_var.get() == "4"
        buttons["C"].invoke()
        app.update()
        app.display.focus_force()
        app.update()
        for key in ("5", "plus", "3"):
            app.display.event_generate(f"<Key-{key}>")
        app.update()
        assert app.display_var.get() == "5+3"
    finally:
        app.destroy()
