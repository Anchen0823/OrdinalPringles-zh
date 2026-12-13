const assert = require('node:assert/strict');
const {translate} = require('../src/zh.js');
const cases = [
  [
    "Increase Successor by 1 (S)",
    "序数 +1（S）"
  ],
  [
    "Maximize Ordinal (M)",
    "极大化序数（M）"
  ],
  [
    "You have 100 Ordinal Powers",
    "你拥有 100 序数点（OP）"
  ],
  [
    "Your 2 Successor Autoclickers click the Successor button 3 times/second",
    "2 个后继自动点击器每秒点击 3 次"
  ],
  [
    "Your Factors are multiplying AutoClicker speed by a total of 8x",
    "因子使自动点击器速度总计乘以 8"
  ],
  [
    "Sacrifice 1e100 Incrementy for 1 Charge",
    "献祭 1e100 增量，获得 1 电荷"
  ],
  [
    "Reward: Factor 2 slightly boosts Tier 2 Automation",
    "奖励：因子 2 小幅强化二级自动化"
  ],
  [
    "[Shifting]",
    "[渐变]"
  ],
  [
    "ψ(Ω^Ω)+ω^2+4",
    "ψ(Ω^Ω)+ω^2+4"
  ],
  [
    "10{3}1000",
    "10{3}1000"
  ],
  [
    "Your Negative Charge divides Incrementy gain by /2 and Incrementy effect by /3",
    "负电荷使增量收益除以 2，增量效果除以 3"
  ],
  [
    "You have 12 Charge (20 total)",
    "你拥有 12 电荷（总计 20）"
  ],
  [
    "Collapse for 10 Cardinals (C)",
    "坍缩以获得 10 基数（C）"
  ],
  [
    "Each Factor's effect is doubled",
    "每个因子的效果翻倍"
  ]
];
for (const [en,zh] of cases) assert.equal(translate(en),zh,en);
console.log('PASS: '+cases.length+' Chinese localization tests');
