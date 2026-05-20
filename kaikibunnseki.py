# -*- coding: utf-8 -*-

import numpy as np
import matplotlib.pyplot as plt

# 日本語のフォントを設定
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Hiragino Maru Gothic Pro', 'Yu Gothic', 'Meirio', 'Takao', 'IPAexGothic', 'IPAPGothic', 'VL PGothic', 'Noto Sans CJK JP']


import pandas as pd


####################################
# 散布図を描画する関数(プロット点のラベルを変更できる版)
# x,y: データ
# xlabel : x軸のラベル
# ylabel : y軸のラベル
# data_name : 画像保存の時のファイル名に利用
# plot_labels : プロットされる点に付けるラベル
#               （データ数文のリスト．指定しない場合は1～nの数字になる）
####################################
def drawScatter(x,y,xlabel,ylabel,data_name,plot_labels = None):     
    plt.clf()

    # グラフの軸ラベル等の設定
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True)

    b1 = getb1(x,y)
    b0 = getb0(x,y,b1)

    R2 = getR2(x,y,b0,b1)
    freeR2 = getfreeR2(x,y,b0,b1)

    x_line = np.array([min(x),max(x)])
    y_line = b0 + b1*x_line

    label = f"y = {b0:.2f} + {b1:.2f}x\nR^2 = {R2:.3f}\n自由度調整済みR^2 = {freeR2:.3f}"
    plt.plot(x_line,y_line,'r-')

    # plot_labelsが指定されない場合は，1～データ数の数字にする
    if plot_labels is None:
        plot_labels = range(1,x.shape[0]+1)
        
    # 散布図を描画
    for (i,j,k) in zip(x,y,plot_labels):
        plt.plot(i,j,'o')
        plt.annotate(k, xy=(i, j))

    plt.title(label)

    print(SSShow(x,y,b0,b1))

    # プロットを保存（plt.show()の後だと真っ白になるので注意）
    plt.savefig(data_name + ".png")

    plt.show()

#b1を計算する関数
def getb1(x,y):
    # x,yは同じ長さの1次元配列であるとする
    n = x.shape[0]
    
    # b1を計算
    b1 = (n*np.sum(x*y) - np.sum(x)*np.sum(y)) / (n*np.sum(x**2) - (np.sum(x))**2)

    return b1

#b0を計算する関数
def getb0(x,y,b1):
    # x,yは同じ長さの1次元配列であるとする
    n = x.shape[0]
    
    # b0を計算
    b0 = (np.sum(y) - b1*np.sum(x)) / n

    return b0

#寄与率R^2を計算する関数
def getR2(x,y,b0,b1):
    # x,yは同じ長さの1次元配列であるとする
    n = x.shape[0]
    
    # yの平均を計算
    y_mean = np.mean(y)

    # 寄与率R^2を計算
    R2 = 1 - np.sum((y - (b0 + b1*x))**2) / np.sum((y - y_mean)**2)

    return R2

# 自由度調整済み寄与率R^2を計算する関数
def getfreeR2(x,y,b0,b1):
    # x,yは同じ長さの1次元配列であるとする
    n = x.shape[0]
    
    # yの平均を計算
    y_mean = np.mean(y)

    # 自由度調整済み寄与率R^2を計算
    freeR2 = 1 - (1-getR2(x,y,b0,b1))*(n-1)/(n-2)

    return freeR2    

#Veを計算する関数
def getVe(x,y,b0,b1):
    # x,yは同じ長さの1次元配列であるとする
    n = x.shape[0]
    
    # Veを計算
    Ve = np.sqrt(np.sum((y - (b0 + b1*x))**2) / (n-2))

    return Ve

#テコ比を計算する関数
def gettekohi(x,y,b0,b1):
    # x,yは同じ長さの1次元配列であるとする
    n = x.shape[0]
    
    # テコ比を計算
    tekohi = np.sqrt(getSxx(x) / (n * getVe(x,y,b0,b1)**2))

    return tekohi

def SSShow(x, y, b0, b1):
    # x,yは同じ長さの1次元配列であるとする
    t0, t1 = stats.t.interval(0.95, 8) # 区間の開始と終了の値を得る

    for i in range(len(y)):
        print("標準化残差[", i, "] =", (y[i] - b1 * x[i] - b0) / getVe(x,y,b0,b1))

    print("テコ比 =", gettekohi(x,y,b0,b1))

    print("信頼率95%のb1の信頼区間は[", t0 + b1, ",", t1 + b1, "]")

    return
    
####################################
# メイン関数（csvではなく，Excelファイルを読み込む版）
####################################    
if __name__ == "__main__":

    # データの読み込み
    data_name = "lec02_test_data"
    file_name = data_name + ".xlsx"
    
    # Pandas と openpyxl を使って Excelファイルを開く．得られるのはDataFrame型なので注意
    df = pd.read_excel(file_name, header=0, index_col=0, engine='openpyxl')

    # データ部分を取得
    d = df.values

    # 変数名を取得
    variable_name_list = df.columns

    # サンプル名を取得
    sample_name_list = df.index


    # 確認のためデータの中身をprintしてみる
    print("元データ")
    print(d)    

    # データが読み込めたかを確認するため，変数1と変数2で２次元プロットしてみる.
    # プロット点のラベルにsample_name_listを指定
    drawScatter(d[:,0],d[:,1],variable_name_list[0],variable_name_list[1],
                data_name,plot_labels=sample_name_list)