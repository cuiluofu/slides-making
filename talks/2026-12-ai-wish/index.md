---
title: From a Wish to Working Software
subtitle: 许愿时代的软件工程
speaker: 曲腾飞
event: 人工智能课程汇报
date: 2026-12-18
---

## 致谢

- 这次分享整理自我学习南京大学蒋炎岩老师《生成式软件工程》（2026）课程的收获
- 课程主页：[https://jyywiki.cn/GSE/2026/](https://jyywiki.cn/GSE/2026/)，感兴趣的同学可以自己去学

## 今天想说的一句话

- **Prototype is cheap, but the product is hard.**
- 原型：第一次把正常路径走通
- 产品：在约束和变化之下，一直能用、能改、能说清楚为什么对
- 下面先现场做一个原型，再看从原型到产品还差什么
[[搜图：福特 1913 年流水线老照片（原型 vs 量产）]]
- 出处（页脚小字即可）：改写自 Elon Musk 2021-05-03 的推文 "Prototypes are easy, production is hard."

## 许个愿吧！

- 快期末了，我就像平时一样，随口许个愿
  > 帮我写一个Python程序，给我排期末考前的复习计划。四门课：人工智能、算法设计与分析、离散数学、大学英语。离散数学下周二就考了，其他几门在后面。我上午有时候要去实验室，周三晚上要打球，周五下午有体育课。算法我最差，英语基本不用复习但要保持手感。每天别排太满，我晚上效率低。结果生成一个网页，用日历的样子显示……
- 演示：`./demo.sh wish`（终端里实时滚动 DeepSeek 的思考链）
- 翻车：Ctrl+C，然后 `./demo.sh backup`，并说明"这是昨晚同一个愿望的存档"
- [打开备份页面](file:///home/franklin/projects/wish-agent/act1/backup/page.html)
[[搜图：神社里考生挂满的绘马（许愿牌）]]

## 它在想的时候，我们也想一想

- 这个愿望里，有多少事我其实没说清楚？
  - 离散数学"下周二"考：今天是哪天？
  - "其他几门在后面"：具体哪天？
  - "上午有时候去实验室"：哪几天？
  - "别排太满""晚上效率低"：每天几小时？晚上还排不排？
- 还有一条我根本没说出口：**考完的科目就不用再复习了**

## 完成了

- 网页像模像样：日历、统计、倒计时，全都有
- 看三个地方：考试日期从哪来？考完的科目还在复习吗？周五下午排课了吗？
- 完成了……吗？（下一页只放一个大大的问号）
- 配图：今晚彩排生成的页面截图 img/mvp.png

## 它替你做了决定

- 演示：`./demo.sh think`（从思考链里挑出带"假设""默认""算了"的句子）
- 想展开就在 VS Code 打开 `act1/latest/reasoning.md`，Ctrl+F 搜"算了"
- 每一个"算了，就这样吧"，都是**本该问我**的地方
- 模型不笨，它只是替我补齐了我没说出口的决定

## 原型与产品之间

- 两分钟，原型就有了。从原型到产品，还差这些：

| | 原型（刚才两分钟搓的） | 产品（能交给同学用的） |
|---|---|---|
| 要什么 | 它替我猜 | 问清楚，写成数据 |
| 对不对 | 看着像 | 有检查，违规就标红 |
| 需求变了 | 重新许愿，从头再来 | 改一处，检查告诉你哪里坏了 |

- 这三行，就是接下来的三道坎

## 第一道坎：说清楚要什么

- 软件是现实过程在信息世界里的**有损投影**
- 从意图到实现要过两道关：Intent（我想要什么）→ Spec（能检查的规则）→ Impl（实际执行的程序）
- 每一步都在作决定，没确认过的决定会让结果偏离意图
[[生成：Intent → Spec → Impl 三个方块，两两之间有缺口；第一道缺口标"它替你做决定"，第二道标"它定的规则自己没遵守"]]

## 程序员负责什么

- 代码便宜了，程序员负责的是把三类信息分开、管住：
  - **已经决定的**：写成数据，比如考试时间、不可用时段
  - **明确禁止的**：写成规则，比如考完不复习、一个时段只排一门
  - **还没决定的**：去问人，不要"算了"
- 演示：`./demo.sh facts`，看 `data/input_v1.json`

## 反面例子：写了规格，没人检查

- 1999 年，NASA 的火星气候探测器在进入火星轨道时失联
- 接口规格写明推力数据要用公制单位牛·秒，地面软件交出来的却是英制的磅·秒
- 规格写了，实现没遵守，也没有人检查两边对不对得上
- 一份写在文档里、却没人去检查的规格，跟没写差不多
[[搜图：NASA 火星气候探测器艺术图]]

## 第二道坎：能被检查

- 本质复杂性：考试有先后、时段有容量，换成纸笔排也躲不掉
- 附带复杂性：统计写死在页面里，改一处就要手动同步好几处
- 架构的工作：事实只存一份，统计、页面、检查结果都**由它算出来**
[[生成：input.json 和 plan.json 两个数据框，箭头指向 render.py；render.py 输出两样：网页（统计由计划算出）和违规清单（检查器）]]

## 检查器：把规格变成代码

- 比如"考完不复习"，在检查器里就是两行：
  ```python
  if pos[k] >= pos[exam[s["course"]]]:
      flag(f"{s['course']}在考试之后还在复习", k)
  ```
- 演示：`./demo.sh bad` → 浏览器 F5，红格出现；`./demo.sh good` → F5，全绿
- 用肉眼看页面看不出错；交给检查器，错误尽早暴露
- 配图：render.py 的标红截图 img/check_bad.png（现场演示过可跳过）

## 第三道坎：扛住变化

- 需求变了：周三晚上我要去打球
- 演示：`./demo.sh change` → F5，标红两处；`./demo.sh fixed` → F5，全绿
- 需求只改了一行：
  ```diff
  +    {"day": "周三", "slot": "晚上", "reason": "打球"},
  ```
- 计划要重排，这是本质复杂性；统计不用手动同步，附带复杂性被架构消掉了
- 配图：需求变更后标红截图 img/change_red.png（现场演示过可跳过）

## 反面例子：技术债的利息

- 2012 年 8 月 1 日，美国做市商 Knight Capital
- 一段 2003 年就停用的旧功能（Power Peg）一直没删；新功能复用了当年开启它的那个开关
- 上线时 8 台服务器漏更新了 1 台，开关一打开，旧代码醒了
- 45 分钟里，为了处理 212 笔客户订单，发出了 400 多万笔订单，亏损超过 4.6 亿美元
- 没删的旧代码、复用的开关、没人复核的部署，都是平时看不见的债，需求一变就要还
[[生成：大号数字图——45 分钟、212 笔、400 万+ 笔、4.6 亿美元]]

## 原来，这就是软件工程

- 这件事，六十年前就有人撞上了：
  - 1957 年 Dijkstra 结婚登记，"程序员"还不被承认是一种职业，他只好填了"理论物理学家"（他 1972 年图灵奖演讲里回忆的）
  - 1960 年代，想用计算机做的事越来越多，进度、成本、质量和维护却越来越难控制，这叫"软件危机"
  - 1968 年 NATO 会议：能不能像对待其他复杂工程一样，有组织、有依据地开发软件？"软件工程"这个名字由此而来

- 前人早就知道，原型只是开始：
- 1969 年阿波罗 11 号登月时报出 1201、1202 警报，系统重启后恢复了关键任务，登月得以继续：正确不只是算法算对，还包括资源不够、出了意外时怎么办
- 1970 年 Royce 的论文画出了后来被称为"瀑布模型"的图，但他紧接着就说照这样推进风险很大，建议 "do it twice"：先做一个试验性系统，让运行给设计反馈
- 以前写代码贵、返工更贵，所以说"软件不软"；今天原型便宜了，难处没有消失，只是挪了位置
[[搜图：阿波罗导航计算机 DSKY 博物馆照片；瀑布模型示意图]]

- 讲义里的定义：
  > 在成本、时间等约束下，怎样把人的意图变成可以工作、可以运行和维护的软件系统。
- 今天的三道坎（说清楚、能检查、扛变化），说的就是这件事

## 结语

- **Prototype is cheap, but the product is hard.**
- 原型这一侧，交给许愿
- 产品这一侧：要什么、不要什么、哪些还没想好，怎么检查，怎么扛住变化，仍然是程序员的责任
- 谢谢！……还有一个彩蛋

## 彩蛋：一根用了五十年的管子

- 1964 年，McIlroy 在备忘录里写：程序应该能像花园水管一样接起来
- 1973 年，管道进入 Unix 第三版
- 它定下的只是一条规则：前一个程序的输出，就是后一个程序的输入
[[搜图：Unix 管道与标准流示意图]]
- 彩蛋演示：`man tar | codex exec "用三句话告诉我怎么解压 .tar.gz"`
- 1973 年的接口，接上了 2026 年的 AI Agent；中间需求变了无数次，它还在
- 好的架构，设计的不是一个答案，而是一片能继续生长的空间
- （真的）谢谢！

## 参考资料

- 蒋炎岩，《生成式软件工程》2026：[课程主页](https://jyywiki.cn/GSE/2026/) · [第 5 讲](https://jyywiki.cn/GSE/2026/lect5.md)
- Dijkstra，[The Humble Programmer（EWD340, 1972）](https://www.cs.utexas.edu/~EWD/transcriptions/EWD03xx/EWD340.html)
- Naur & Randell 编，[Software Engineering: NATO 1968 会议报告](https://eprints.ncl.ac.uk/158767)（[PDF](https://www.scrummanager.com/files/nato1968e.pdf)）
- Royce，[Managing the Development of Large Software Systems（1970）](https://faculty.washington.edu/hazeline/misc/reserve/royce_waterfall.pdf)
- NASA，[Apollo 11 Program Alarms](https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.1201-pa.html)
- NASA，[Mars Climate Orbiter Mishap Investigation Board Phase I Report（1999）](https://discovery.larc.nasa.gov/PDF_FILES/MCO_report_2.pdf)
- SEC，[Knight Capital 处罚通报新闻稿（2013）](https://www.sec.gov/news/press-release/2013-222)
- McIlroy，[1964 年备忘录（"garden hose"）](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/mdmpipe.html) · [管道的起源](https://dspinellis.github.io/oral-history-of-unix/frs122/unixhist/tools.htm)
- OpenAI，[Codex 非交互模式](https://developers.openai.com/codex/noninteractive)
