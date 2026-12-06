# TAICA 生成式 AI｜Lab 11：補交第一週作業（畫函數圖形）

Lab 11 的題目是從過往作業挑一份重做。這裡重做的是**第一週作業「在 Colab 畫一個函數圖形」**，作品是「夜櫻：把同一個極座標函數疊九層」。

$$r(\theta)=3.8+\sin(7\theta)+0.35\,\sin(14\theta)$$

- Colab：https://colab.research.google.com/github/arvin611ch/taica-lab11-redo-week1/blob/main/lab11_redo_week1_night_sakura.ipynb
- 繳交文字：[submission.md](submission.md)

![夜櫻](screenshots/colab_main_figure.png)

## 檔案

| 檔案 | 說明 |
|---|---|
| `lab11_redo_week1_night_sakura.ipynb` | 作業本體，已含執行結果 |
| `submission.md` | 貼到課程平台的繳交文字 |
| `SPEC.md` | Lab 11 與第一週的作業說明原文、老師固定四行的出處 |
| `screenshots/` | `colab_*.png` 是公開 Colab 連結未登入時的實際畫面（繳交用）；`shot_*.png`、`full_page.png` 是本機轉成網頁後的截圖 |
| `build_notebook.py` | 產生 notebook 的腳本 |

## 重新產生

```
python build_notebook.py
python -m jupyter nbconvert --to notebook --execute --inplace lab11_redo_week1_night_sakura.ipynb
```

需要 numpy、pandas、matplotlib、nbformat、nbconvert、ipykernel。已在 numpy 2.0.2／pandas 2.2.2／matplotlib 3.10.0（接近 Colab 的版本）與 numpy 2.5.4／pandas 3.1.0／matplotlib 3.11.2 下從頭跑完，沒有錯誤。
