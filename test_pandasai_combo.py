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

queries = [
    ("5min_vol>90% + std>90% + 1min_oi_diff<10%",
     "筛选同时满足 KlineDMU_v0_5min__volume>其90%分位数 且 MdDMU_v0__std>其90%分位数 且 KlineDMU_v0_1min__oi_diff<其10%分位数 的数据，计算 BiquotePEU_v0_60_1_1__pnl 的均值、总和和样本数。"),

    ("5min_vol>90% + std>75%",
     "筛选同时满足 KlineDMU_v0_5min__volume>其90%分位数 且 MdDMU_v0__std>其75%分位数 的数据，计算 BiquotePEU_v0_60_1_1__pnl 的均值、总和和样本数。"),

    ("5min_vol>80% + std>80%",
     "筛选同时满足 KlineDMU_v0_5min__volume>其80%分位数 且 MdDMU_v0__std>其80%分位数 的数据，计算 BiquotePEU_v0_60_1_1__pnl 的均值、总和和样本数。"),

    ("5min_vol>95% + std>90%",
     "筛选同时满足 KlineDMU_v0_5min__volume>其95%分位数 且 MdDMU_v0__std>其90%分位数 的数据，计算 BiquotePEU_v0_60_1_1__pnl 的均值、总和和样本数。"),

    ("5min_vol>90% + quantile<25%",
     "筛选同时满足 KlineDMU_v0_5min__volume>其90%分位数 且 MdDMU_v0__quantile<其25%分位数 的数据，计算 BiquotePEU_v0_60_1_1__pnl 的均值、总和和样本数。"),

    ("5min_vol>90% + 5min_oi_diff>75%",
     "筛选同时满足 KlineDMU_v0_5min__volume>其90%分位数 且 KlineDMU_v0_5min__oi_diff>其75%分位数 的数据，计算 BiquotePEU_v0_60_1_1__pnl 的均值、总和和样本数。"),

    ("1min_vol>90% + std>90%",
     "筛选同时满足 KlineDMU_v0_1min__volume>其90%分位数 且 MdDMU_v0__std>其90%分位数 的数据，计算 BiquotePEU_v0_60_1_1__pnl 的均值、总和和样本数。"),
]

for name, q in queries:
    try:
        r = df.chat(q)
        print(f"\n=== {name} ===")
        print(r)
    except Exception as e:
        print(f"\n=== {name} === ERROR: {e}")
