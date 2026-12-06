"""產生補交第一週作業的 notebook（未執行版）。

用法：python build_notebook.py
產生後再用 nbconvert 執行一次，把輸出寫回同一個檔案。
"""

from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

OUT = Path(__file__).resolve().parent / "lab11_redo_week1_night_sakura.ipynb"

cells = []


def md(text):
    cells.append(new_markdown_cell(text.strip("\n")))


def code(text):
    cells.append(new_code_cell(text.strip("\n")))


md(r"""
# 補交第一週作業｜在 Colab 畫一個函數圖形

## 夜櫻：把同一個極座標函數疊九層

| 項目 | 內容 |
|---|---|
| 補交的作業 | **第一週作業** |
| 原作業主題 | 請在 Colab 中畫一個函數圖形 |
| 這份作品 | 用一個極座標函數畫出夜裡的櫻花 |
| 學校／學號／系級／姓名 | 陽明交大／113611097／百川／江晟維 |

> **執行方式**：選「執行階段 → 全部執行」。不需要另外安裝套件，也不需要上傳檔案。

**內容**

1. 匯入套件
2. 函數：一個半徑隨角度變的圓
3. 參數實驗：$k$ 和 $c$ 各管什麼（圖 1）
4. 主圖：夜櫻（圖 2）
5. 重點整理，以及和第一週原版的差異
""")

md(r"""
## 1. 匯入套件

老師固定的四行，照抄不改。後面的計算和畫圖只用這四行讀進來的東西。
""")

code(r"""
%matplotlib inline

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
""")

md(r"""
## 2. 函數：一個半徑隨角度變的圓

一般的函數圖是 $y=f(x)$。這裡改用**極座標**：給一個角度 $\theta$，函數回答「這個方向離原點多遠」。

$$r(\theta)=a+b\,\sin(k\theta)+c\,\sin(2k\theta)$$

| 參數 | 這份作品的值 | 作用 |
|:---:|:---:|---|
| $a$ | 3.8 | 基本半徑。只留 $a$ 的話就是一個圓 |
| $b$ | 1 | 花瓣凸出去多少 |
| $k$ | 7 | 繞一圈重複幾次，也就是花瓣數 |
| $c$ | 0.35 | 第二個波的大小，決定花瓣歪不歪、會不會分岔 |

畫圖時再換回平面座標：

$$x=r(\theta)\cos\theta,\qquad y=r(\theta)\sin\theta$$
""")

code(r"""
def radius(theta, k=7, a=3.8, b=1.0, c=0.35):
    # 極座標函數 r(θ) = a + b·sin(kθ) + c·sin(2kθ)
    return a + b * np.sin(k * theta) + c * np.sin(2 * k * theta)


def to_xy(theta, r, scale=1.0, turn=0.0, cx=0.0, cy=0.0):
    # 極座標 → 平面座標；可以縮放、旋轉、搬到 (cx, cy)
    x = cx + scale * r * np.cos(theta + turn)
    y = cy + scale * r * np.sin(theta + turn)
    return x, y


# 0 到 2π 切成 2400 個角度，曲線才會平滑
theta = np.linspace(0, 2 * np.pi, 2400)
r = radius(theta)
x, y = to_xy(theta, r)

print(f"最大半徑 {r.max():.3f}，最小半徑 {r.min():.3f}")

# 每隔 200 個點取一個出來看
pd.DataFrame({"theta": theta, "r": r, "x": x, "y": y}).iloc[::200].round(3)
""")

md(r"""
## 3. 參數實驗：$k$ 和 $c$ 各管什麼

畫主圖之前，先一次只改一個參數，看形狀怎麼變。

- **上排**固定 $c=0.35$，把 $k$ 換成 3、5、7、9。
- **下排**固定 $k=7$，把 $c$ 換成 0、0.35、0.7、1.0。
""")

code(r"""
NIGHT = "#0b1026"   # 夜空的底色，兩張圖共用

fig, axes = plt.subplots(2, 4, figsize=(13, 6.8), facecolor=NIGHT)

# 上排：改 k
for ax, k in zip(axes[0], [3, 5, 7, 9]):
    px, py = to_xy(theta, radius(theta, k=k))
    ax.fill(px, py, color="#ff8fca", alpha=0.35, linewidth=0)
    ax.plot(px, py, color="#ffd0ea", linewidth=1.6)
    ax.set_title(f"k = {k}", color="white", fontsize=13)

# 下排：改 c
for ax, c in zip(axes[1], [0.0, 0.35, 0.7, 1.0]):
    px, py = to_xy(theta, radius(theta, c=c))
    ax.fill(px, py, color="#b39cff", alpha=0.35, linewidth=0)
    ax.plot(px, py, color="#e3d9ff", linewidth=1.6)
    ax.set_title(f"c = {c}", color="white", fontsize=13)

for ax in axes.ravel():
    ax.set_facecolor(NIGHT)
    ax.set_aspect("equal")
    ax.set_xlim(-6.2, 6.2)
    ax.set_ylim(-6.2, 6.2)
    ax.axis("off")

fig.text(0.5, 0.965, "Figure 1    top: change k (c = 0.35)      bottom: change c (k = 7)",
         color="#b9c8ef", ha="center", fontsize=12)
plt.tight_layout(rect=(0, 0, 1, 0.95))
plt.show()
""")

md(r"""
### 圖 1 怎麼讀

**上排**：$k$ 是多少，花瓣就有幾片，因為 $\sin(k\theta)$ 繞一圈剛好重複 $k$ 次。

**下排**：$c$ 變大的過程中，形狀變了兩次。

1. $c=0$：每片花瓣左右對稱。
2. $c=0.35$：花瓣還是 7 片，但全部往同一邊歪，像風車。
3. $c=0.7$ 以後：每片花瓣分成一大一小，突起變成 14 個。

第 2 步變第 3 步的分界可以算出來。令 $u=k\theta$，花瓣的頂點是 $r$ 對 $\theta$ 微分等於 0 的地方：

$$\frac{dr}{d\theta}=k\,\bigl[\,b\cos u+2c\cos 2u\,\bigr]=0$$

代入 $\cos 2u=2\cos^2u-1$，變成 $\cos u$ 的二次方程式：

$$4c\cos^2u+b\cos u-2c=0\quad\Longrightarrow\quad\cos u=\frac{-b\pm\sqrt{b^2+32c^2}}{8c}$$

取正號的解一定落在 $-1$ 和 $1$ 之間。取負號的解要 $c>b/2$ 才落在這個範圍內，這時才多出一組頂點。

> $c<\dfrac{b}{2}$：每個週期只有一個頂點，花瓣數是 $k$。
>
> $c>\dfrac{b}{2}$：每個週期有兩個頂點，突起數變成 $2k$。

這份作品 $b=1$，分界就是 $c=0.5$。下面用程式直接數突起，對一下這個結論。
""")

code(r"""
def count_bumps(k, c, n=20000):
    # 繞一圈，數 r(θ) 有幾個局部最大值（比左右兩邊都大的點）
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    rr = radius(t, k=k, c=c)
    return int(np.sum((rr > np.roll(rr, 1)) & (rr >= np.roll(rr, -1))))


c_values = [0.0, 0.2, 0.35, 0.49, 0.51, 0.7, 1.0]
pd.DataFrame({
    "c": c_values,
    "和分界 0.5 比": ["小於" if c < 0.5 else "大於" for c in c_values],
    "突起數（k = 7）": [count_bumps(7, c) for c in c_values],
})
""")

md(r"""
$c=0.49$ 還是 7 個，$c=0.51$ 就變成 14 個，和算出來的分界一致。

主圖選 $c=0.35$：花瓣數不變，但每一片都往同一邊歪，整朵花看起來像在轉。
""")

md(r"""
## 4. 主圖：夜櫻

整張圖只用第 2 節的那個函數，疊了四種東西：

| 順序 | 畫什麼 | 怎麼畫 |
|:---:|---|---|
| 1 | 星空 | 220 個大小不一的散點。亂數種子固定，每次執行結果相同 |
| 2 | 花瓣 | 同一條曲線畫 9 次，一次比一次小，每次多轉 $\pi/7$，顏色由深紫紅到淺粉 |
| 3 | 花蕊 | 中心一個黃點，外圈 14 個小點 |
| 4 | 飄落的小花 | 同一個函數把 $k$ 改成 5、縮到很小，隨機放在主花外圍 |

相鄰兩片花瓣差 $2\pi/7$，所以每層多轉 $\pi/7$ 剛好是半片花瓣。內層的花瓣會落在外層兩片花瓣的中間，看起來才像一層一層開出來。
""")

code(r"""
rng = np.random.default_rng(24)   # 固定亂數種子

fig, ax = plt.subplots(figsize=(9, 9), facecolor=NIGHT)
ax.set_facecolor(NIGHT)

# 1. 星空
ax.scatter(rng.uniform(-7.5, 7.5, 220), rng.uniform(-7.5, 7.5, 220),
           s=rng.uniform(2, 18, 220), color="#dce8ff", alpha=0.38, linewidths=0)

# 2. 九層花瓣：同一條 r(θ)，逐層縮小、每層多轉半片花瓣
layers = 9
for i, s in enumerate(np.linspace(1.0, 0.26, layers)):
    px, py = to_xy(theta, r, scale=s, turn=i * np.pi / 7)
    color = plt.cm.RdPu(0.82 - 0.62 * i / (layers - 1))   # 外層深、內層淺
    ax.fill(px, py, color=color, alpha=0.62, linewidth=0, zorder=2 + i)
    ax.plot(px, py, color="#fff0fa", linewidth=0.7, alpha=0.45, zorder=2 + i)

# 3. 花蕊
ax.scatter(0, 0, s=2200, color="#ffe66d", alpha=0.18, linewidths=0, zorder=20)
ax.scatter(0, 0, s=330, color="#ffe66d", edgecolors="#fff7c2", linewidths=1.5, zorder=21)
t14 = np.linspace(0, 2 * np.pi, 14, endpoint=False)
ax.scatter(0.62 * np.cos(t14), 0.62 * np.sin(t14), s=26, color="#fff7c2", zorder=22)

# 4. 飄落的小花：k = 5，放在主花外圍，彼此不重疊
centers = []
while len(centers) < 16:
    cx, cy = rng.uniform(-7, 7, 2)
    too_close_to_flower = np.hypot(cx, cy) < 5.6
    on_the_text = cy > 5.9 or cy < -6.3
    overlaps = any(np.hypot(cx - ox, cy - oy) < 1.3 for ox, oy in centers)
    if too_close_to_flower or on_the_text or overlaps:
        continue
    centers.append((cx, cy))
    px, py = to_xy(theta, radius(theta, k=5), scale=rng.uniform(0.07, 0.15),
                   turn=rng.uniform(0, 2 * np.pi), cx=cx, cy=cy)
    ax.fill(px, py, color="#ffb6df", alpha=rng.uniform(0.45, 0.85), linewidth=0, zorder=3)
    ax.scatter(cx, cy, s=8, color="#ffe66d", zorder=4)

# 標題與公式
ax.text(0, 6.75, "NIGHT SAKURA", color="#fff0fa", fontsize=22, fontweight="bold", ha="center")
ax.text(0, 6.1, "Figure 2    nine layers of one polar function", color="#b9c8ef",
        fontsize=12, ha="center", style="italic")
ax.text(0, -7.0, r"$r(\theta)=3.8+\sin(7\theta)+0.35\,\sin(14\theta)$",
        color="#ffd0ea", fontsize=16, ha="center")

ax.set_aspect("equal")
ax.set_xlim(-7.6, 7.6)
ax.set_ylim(-7.6, 7.6)
ax.axis("off")
plt.show()
""")

md(r"""
## 5. 重點整理

- **函數**：$r(\theta)=3.8+\sin(7\theta)+0.35\sin(14\theta)$，再用 $x=r\cos\theta$、$y=r\sin\theta$ 畫到平面上。
- **參數**：$k$ 決定花瓣數。$c$ 小於 $b/2$ 時花瓣只是歪向一邊，大於 $b/2$ 才會分岔。這個分界先用微分算出來，再用程式數突起確認。
- **主圖**：同一條曲線縮小、旋轉後疊九層。外圍的小花是同一個函數把 $k$ 換成 5。

### 和第一週原版的差異

| | 第一週原版 | 這一版 |
|---|---|---|
| 匯入套件 | numpy、pandas、matplotlib、seaborn，沒有 `%matplotlib inline` | 老師固定的四行，照抄不改 |
| 圖 | 一條七瓣曲線加星空 | 同一個函數疊九層，加上 $k=5$ 的小花。另有一張參數對照圖 |
| 文字註解 | 一段作業重點說明 | 公式、參數表、分界的推導、每張圖的讀法 |
| 對 $\sin(14\theta)$ 的說明 | 寫成「讓花瓣邊緣有更細緻的波紋」，沒有驗證 | 算過也數過：$c=0.35$ 時花瓣只會歪向一邊，$c>0.5$ 才會多出小瓣 |

本作業依課程規定與生成式 AI 協同製作。
""")

nb = new_notebook(cells=cells)
nb.metadata = {
    "colab": {"provenance": []},
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python"},
}
nbformat.write(nb, OUT)
print("已產生", OUT, "共", len(cells), "格")
