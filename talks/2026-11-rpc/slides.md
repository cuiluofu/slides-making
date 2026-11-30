---
marp: true
theme: qdu
paginate: true
---

<!-- _class: lead -->

# RPC 让远程调用像在本机调用函数一样容易，使大规模分布式开发变成可能

Birrell & Nelson，《Implementing Remote Procedure Calls》，ACM TOCS 1984

汇报人：老曲

---

## 当多台计算机开始工作

### 一台机器不够用，就让多台机器分工

- 当程序越来越复杂，一台计算机可能就计算不下了
- 多台计算机分工合作就是必然的选择

![w:900](img/timeline.svg)

---

## 真正的瓶颈

### 难的不是计算，而是机器之间的通信

- 20 世纪 80 年代之前，就已经有了一些编程工具实现功能
- 可尚无法解决不同电脑间的通信
- 分布式系统只是极少数通信专家能做的事
- 即使是对系统有丰富经验的人可能也无法操作

* _✦ 瓶颈不在工具，而在通信_

---

## 真正的瓶颈

### 手写通信 vs 一次调用（示意）

```text
pkt = build_packet(dst=server, op=LOOKUP, args=encode(name))
send(pkt)
while not (reply := recv(timeout=t)):   # 丢包了？重发
    send(pkt)
check_seq(reply); result = decode(reply.body)
```

```text
result = Directory.Lookup(name)          # 用 RPC
```

---

## RPC(Birrell & Nelson 1984) 让远程通信变为可能

### 源头工作：《Implementing Remote Procedure Calls》

- 一个源头的工作是 Implementing Remote Procedure Calls
- 脱胎于 Nelson 的博士工作（CMU，1981）

> 🖼 待补图：Nelson / Birrell 照片（作者自行放入 img/）

---

## 有效的远程调用设计要考虑的问题

### 三个关键词

- 语义简单 (semantics simple)
- 效率 (efficiency)
- 通用性 (generality)

---

## 当多台计算机开始工作

### 个人工作站：人手一台，再用以太网连起来

![h:330](img/102710353.03.01.lg.jpg)

###### 图源：Computer History Museum，Xerox Alto Computer（目录号 102710353）
