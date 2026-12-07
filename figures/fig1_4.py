"""Рисунок 1.4: точність голосування більшістю n агентів з точністю p (формула (1.3)).

Розрахунок, а не експеримент: припущення незалежних помилок агентів. Штрихова лінія
показує протилежний крайній випадок, коли всі агенти помиляються однаково.
"""
from math import comb
import matplotlib.pyplot as plt

def majority(p, n):
    return sum(comb(n, k) * p**k * (1 - p)**(n - k) for k in range(n // 2 + 1, n + 1))

ns = [1, 3, 5, 7, 9, 11]
fig, ax = plt.subplots(figsize=(7.5, 3.8))
for p, col in [(0.6, "#9ecae1"), (0.7, "#3182bd"), (0.8, "#08519c")]:
    ax.plot(ns, [majority(p, n) for n in ns], "o-", color=col, label=f"p = {p}".replace(".", ","))
    ax.hlines(p, 1, 11, colors=col, linestyles="--", lw=1)
ax.set_xlabel("Кількість агентів n")
ax.set_ylabel("Точність рішення більшістю")
ax.set_xticks(ns)
ax.set_ylim(0.5, 1.0)
ax.yaxis.set_major_formatter(lambda v, _: f"{v:.1f}".replace(".", ","))
ax.spines[["top", "right"]].set_visible(False)
ax.plot([], [], "--", color="#636363", lw=1, label="однакові помилки\nусіх агентів")
ax.legend(frameon=False, fontsize=8, title="незалежні помилки:", title_fontsize=8, loc="center left", bbox_to_anchor=(1.01, 0.5))
fig.tight_layout()
fig.savefig(__file__.replace(".py", ".png"), dpi=200)
print(round(majority(0.7, 5), 4), round(majority(0.7, 3), 4), round(majority(0.6, 5), 4))
