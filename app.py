# app.py 期货日内模拟交易，读取历史+实时行情
import streamlit as st
import akshare as ak
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="期货日内模拟盘", layout="wide")
st.title("期货AI日内模拟交易系统")

# 选择品种
symbol = st.selectbox("选择期货品种", ["bc0", "rb0", "jm0", "i0"])
# 获取K线 1分钟
df = ak.futures_zh_minute_sina(symbol=symbol, period="1")
df = df.sort_values("datetime").reset_index(drop=True)
st.subheader("1分钟K线（日内行情）")
st.dataframe(df.tail(100))

# 画图
fig, ax = plt.subplots(figsize=(10,4))
ax.plot(df["datetime"], df["close"], label="收盘价")
ax.set_title(f"{symbol} 1分钟K线")
ax.legend()
st.pyplot(fig)

# 模拟资金初始化
if "balance" not in st.session_state:
    st.session_state.balance = 10000
    st.session_state.position = 0
    st.session_state.trade_log = []

st.write(f"当前账户资金：{st.session_state.balance:.2f}")
st.write(f"持仓：{st.session_state.position}")

# 交易按钮
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("做多开仓"):
        if st.session_state.position == 0:
            price = df.iloc[-1]["close"]
            st.session_state.position = price
            st.session_state.trade_log.append(("开多", price))
with col2:
    if st.button("做空开仓"):
        if st.session_state.position == 0:
            price = df.iloc[-1]["close"]
            st.session_state.position = -price
            st.session_state.trade_log.append(("开空", price))
with col3:
    if st.button("平仓"):
        if st.session_state.position !=0:
            now_p = df.iloc[-1]["close"]
            if st.session_state.position > 0:
                profit = now_p - st.session_state.position
            else:
                profit = abs(st.session_state.position) - now_p
            st.session_state.balance += profit
            st.session_state.trade_log.append(("平仓", now_p, f"盈亏:{profit:.2f}"))
            st.session_state.position = 0
st.subheader("交易记录")
st.write(st.session_state.trade_log)
