import litellm
litellm.suppress_debug_info = True

import pandas as pd
import pandasai as pai
from pandasai_litellm.litellm import LiteLLM
import os

os.environ["LITELLM_LOG"] = "ERROR"
os.environ["ANTHROPIC_API_KEY"] = "sk-cp-4Ooc6OIprvCpF31WYHmA3U94ZP0-cirb_MDW9eEVgwtMmp0wioOPIyiVCBvYQee_nBamN1ACBxObKprV5GMSFkIkANe2dYsocjLNmWEJClMCGyT-omJbWC8"
os.environ["ANTHROPIC_BASE_URL"] = "https://api.minimaxi.com/anthropic"

llm = LiteLLM(model="anthropic/MiniMax-M2.5-highspeed")
pai.config.set({"llm": llm})

raw_df = pd.read_csv("TL2603_2026-01-05_all_factors.csv")
df = pai.DataFrame(raw_df)

# 1. 深挖 KlineDMU_v0_5min__volume 的更细分位数
print("=== 1. KlineDMU_v0_5min__volume 细分 ===")
r1 = df.chat("将数据按 KlineDMU_v0_5min__volume 分成10组(十分位数)，计算每组的 BiquotePEU_v0_60_1_1__pnl 均值和样本数，返回dataframe。")
print(r1)

# 2. 试试 KlineDMU_v0_1min__volume 的高分位
print("\n=== 2. KlineDMU_v0_1min__volume 细分 ===")
r2 = df.chat("将数据按 KlineDMU_v0_1min__volume 分成10组(十分位数)，计算每组的 BiquotePEU_v0_60_1_1__pnl 均值和样本数，返回dataframe。")
print(r2)

# 3. 双因子组合：5min volume高 + std高
print("\n=== 3. 双因子: 5min_volume>90%分位 且 MdDMU_v0__std>90%分位 ===")
r3 = df.chat("筛选同时满足 KlineDMU_v0_5min__volume 大于其90%分位数 且 MdDMU_v0__std 大于其90%分位数 的数据，计算 BiquotePEU_v0_60_1_1__pnl 的均值和样本数。")
print(r3)

# 4. 双因子组合：5min volume高 + oi_diff低
print("\n=== 4. 双因子: 5min_volume>90%分位 且 KlineDMU_v0_1min__oi_diff<10%分位 ===")
r4 = df.chat("筛选同时满足 KlineDMU_v0_5min__volume 大于其90%分位数 且 KlineDMU_v0_1min__oi_diff 小于其10%分位数 的数据，计算 BiquotePEU_v0_60_1_1__pnl 的均值和样本数。")
print(r4)

# 5. 双因子组合：5min volume高 + cum_avg低
print("\n=== 5. 双因子: 5min_volume>90%分位 且 MdDMU_v0__cum_avg<10%分位 ===")
r5 = df.chat("筛选同时满足 KlineDMU_v0_5min__volume 大于其90%分位数 且 MdDMU_v0__cum_avg 小于其10%分位数 的数据，计算 BiquotePEU_v0_60_1_1__pnl 的均值和样本数。")
print(r5)
