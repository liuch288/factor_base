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

factors = [
    "MdDMU_v0__quantile",
    "MdDMU_v0__std",
    "SpreadDMU_v0__spread",
    "KlineDMU_v0_1min__volume",
    "KlineDMU_v0_1min__oi_diff",
    "KlineDMU_v0_5min__volume",
    "KlineDMU_v0_5min__oi_diff",
    "MdDMU_v0__ob_avg",
    "MdDMU_v0__cum_avg",
    "MdDMU_v0__exec_avg",
]

for f in factors:
    q = (f"将数据按 {f} 分成4组：小于10%分位数、10%-50%分位数、50%-90%分位数、大于90%分位数。"
         f"分别计算每组的 BiquotePEU_v0_60_1_1__pnl 均值和样本数，返回一个dataframe。")
    try:
        r = df.chat(q)
        print(f"\n=== {f} ===")
        print(r)
    except Exception as e:
        print(f"\n=== {f} === ERROR: {e}")
