---
id: "circle-37223193"
title: "鸭哥的工程能力，是从哪儿来的？"
source_type: "community-post"
source_url: "https://www.superlinear.academy/c/recording/where-yages-engineering-ability-comes-from"
published_at: "2026-10-08T03:09:22.120Z"
updated_at: "2026-11-22T07:13:50.856Z"
snapshot_at: "2026-12-02"
community_space: "活动回放"
community_space_slug: "recording"
source_visibility: "public"
content_status: "current"
rights_scope: "first-party"
license: "CC-BY-4.0"
third_party_exclusions: true
contact_data_redacted: true
author: "Yuzheng Sun"
publisher: "Yuzheng Sun"
original_author: "Yuzheng Sun"
content_origin: "yuzheng-published-text"
generation_method: "not-established"
evidence_role: "published-source"
yuzheng_stance_weight: "direct-with-quotation-boundaries"
attribution_note: "立正账号发表的节目伴读，按话题整理并转述对话。发言归节目中相应的人。逐字引用请核对原节目，嘉宾发言与其他第三方材料保留原权利。"
source_family: "https://www.superlinear.academy/c/recording/where-yages-engineering-ability-comes-from"
language: "zh"
source_context: "Dated published post or reply; preserve the distinction between publisher, narrator, and quoted contributor."
---

<!-- provenance:start -->
> Attribution / 归属：立正账号发表的节目伴读，按话题整理并转述对话。发言归节目中相应的人。逐字引用请核对原节目，嘉宾发言与其他第三方材料保留原权利。
<!-- provenance:end -->

# 鸭哥的工程能力，是从哪儿来的？

> [原文](https://www.superlinear.academy/c/recording/where-yages-engineering-ability-comes-from) · 2026-10-08

**TL;DR**

- 这16分钟剪自我和鸭哥的一场工作实况，讲他平时评工具、拆工程问题的那些判断是怎么练出来的。我们本来在讨论AI Architect这门课教什么，聊着聊着就追问到了这里。
- 一是大量真刀真枪地练。AI出来之前，他一年手写几十万行代码；工作里写的是重要产品上线跑的代码，出了问题半夜要被叫起来。PhD前两年一年读上千篇论文；别人说一样东西不行，他就做一个出来给人看。
- 二是让外界来修正自己。他说只做自己用的复杂项目，容易觉得“我好强”；他自己愿意把东西放到真实环境里摸爬滚打，做实验找原因，把以前的想法写下来，发现错了就改。
- 三是吃过见过，才看得出新东西里的老问题。他从LangChain看出过度抽象，从MCP看出它在走RPC的老路，从RAG想到自己做了十几年的搜索引擎。
- 把旧经验连到新问题上的本事从哪儿来、课上怎么教，我们俩都没讲透。完整90分钟对话在AI Architect课程里，链接在文末。

## 这段对话是怎么来的

我们本来在讨论AI Architect这门课到底在教什么。聊到课里讲的那些做法，我问鸭哥：你凭什么确定这些是对的？他说这更像一种taste、一种craft，真要严格论证，“会陷入无限的扯皮”，又说：“这个好像是一个把我问倒了的问题。”

他提议把过去那些当时大家都不看好、后来都应验了的预测列出来。这些我都知道，“你给我一个论据，我只是知道了鸭哥更厉害了”。我说：**“我要的不是proof，我要的是why。”**

最后我换了个问法：假设有个工作年头比你还长的程序员，放下所有执念和偏见，就想成为你，你告诉对方差在哪。鸭哥说：“这个思路特别好，一下就让我很有表达欲。”

下面这16分钟，从接下来的对话和后面聊LangChain的一段里挑出来，按话题分成8节，画面顶部能看到讲到哪一节。

## 大量真刀真枪地练

我请他把“大量练习”说成数字。AI时代之前，他学生时代一年一般写几十万行代码，说完马上补了一句：**“当然代码量本身说明不了什么。”** 工作以后，天文、马拉松这些公司外的side projects一年也是几十万行，比公司内还多。那时候“就必须纯手”，很少能复制粘贴。

更要看的是代码去了哪儿。几乎每份工作，他都同时管infra和model training，写的是重要产品的production code，“都是serve，而且我要on call的”。用他的话说，这是“要对自己的代码质量负责，必须要遵循standard practice，否则自己半夜会被on-call叫起来的那种”。

论文，他记得至少PhD前两年“一年是千这个量级”。工作以后主要带学生：只读学生草稿里的引用文献，再教学生换一个framework，把同样的工作重讲一遍，“中的概率就会大很多”。

工程上什么好、什么不好，以前主要靠知乎：“因为我大喷子，我经常去知乎上面喷人家，所以也是后来搞了十几万粉，主要是看我喷人。”要喷，先得弄懂，他管这叫hate-driven learning。刚才让他去“喷”那位程序员，他说“我一下就知道怎么回答这个问题”，也是这个道理。还有一种冲动：

> “你不是说这玩意不行吗？我非做一个出来给你看。”

于是很快搓一个出来。退乎之前，很多demo的截图、视频和开源代码都留在知乎上。

## 让外界来修正自己

鸭哥对那位程序员说的第一条，是别待在“象牙塔”里：缺少feedback loop，“天天去做一个全世界只有他一个人用的一个非常复杂的项目”，没有外部修正，“反而会给人一种幻觉，哇，我好强”。越复杂不等于越厉害，还丢掉了被修正的机会。

讲到自己，他换成了第三人称：“而鸭哥强的地方在……非常愿意把自己的东西放到field里面去，去摸爬滚打，有什么东西feedback就吸收。”为了满足好奇心，他会做实验找原因，ablation做出来，常常发现之前的认知是错的，有intellectual honesty，就及时改过来。

问他平时怎么复盘，他说：“一方面是要有持续的输入，一方面要合订本。”输入靠他那个每天发两三篇文章的AI网站，“它的目的其实是帮我自己去学习”：AI替他盯着这个领域，筛选、综合成他看得懂的东西，看完顺手发出去，“而不是单纯的看三大顶会，然后哇，我又核弹又爆炸了，我瘫坐在椅子上”。合订本，是把以前的想法写下来，“不论是AI还是读者还是你自己，就会发现，哎，我以前搞错了”。

他当场举了一个：原来认为ChatGPT做广告是一条死路，用户的信任会被广告破坏，现在看它越做越好，正在反思为什么。我倒还觉得是死路，只是理由跟他原来的不一样。

## 吃过见过，才看得出老问题

单拿上面哪一条，鸭哥说“你总是能找到很多人是这样的”。他还讲了两条：做过很多领域的项目，“吃过见过”，跟领域专家很快就能聊到一块；能很快抓住一个领域的直觉，“每一个领域都有几个这样最简单的直觉”。

聊LangChain那段，最能看出这些积累怎么进到判断里。他把两件事分开骂：一件是打补丁，没有tool call就补个tool parser，context window小就补个memory，模型一补上这些能力，补丁就没用了，这是transient；另一件是over abstraction，“实在是太恶心了”。我问他凭什么知道它不对。“因为我真的用过。”想改一个prompt，要一路跳这个class、那个class，“我都疯了”。

用LangChain的人很多，为什么这些人没意识到？他的hypothesis还是“吃过见过”：“我知道一个设计良好的library它应该是什么样的。”没吃过见过的人，会以为“software engineer就应该是这样”。MCP也是，“我知道RPC踩过那么多坑，我就知道他在走老路”；RAG也是，“因为我自己做过十几年的搜索引擎”；说到Jev，他觉得又回到了类似fine-tune的那条路，“我们以前都是fine tune”。

我接了一句：**“我手下管了那么多machine learning engineer，我不知道有任何一个人可以做出这个联系。”** 见多识广只是必要条件，还得能connect the dots。他自己倒不觉得这有什么特别，前面还以为做了十几年的人去看MCP都会觉得奇怪。我说这对他来说非常直观，可能是mental model带来的。他回了两个字：“还行。”

## 还没讲透的

有几处我们都没讲透。我观察他会把问题reduce到原理，一直在构建、修正自己的mental model，追MCP的来龙去脉也是顺着这个模型在追。可我自己也说：“我描述出来，但是我不知道这个东西怎么怎么怎么总结。”

我还讲到码力。刚认识鸭哥时，有朋友说他是自己认识的人里码力最强的。所谓码力最强，就是一个公司里可能要一个团队做一个月的事，他可能一个周末就搞定，那还是靠手写代码的时候。鸭哥拿做咖啡作比，“没有无效动作”，“所有东西都是intentional的”，又说这“听起来好像很简单，但是它背后我感觉特别难”。

这些追问是从课程讨论里岔出去的，完整对话后面又绕回了课程。我问：有了AI，为什么还要买课？能比Claude给得更多吗？他说：“可以，原因是Claude没有taste。”课程这部分聊完，我说：“我觉得还有很多很多很多东西要讲没讲透。”

[90分钟完整对话：课代表和鸭哥工作的实况（二）｜高手的判断从哪里来？](https://www.superlinear.academy/c/aa/sections/840969/lessons/4669557)放在AI Architect课程的“案例与分析”里，附精校字幕和逐字稿。鸭哥的正式背景，见他的[个人介绍](https://yage.ai/pages/about.html)。
