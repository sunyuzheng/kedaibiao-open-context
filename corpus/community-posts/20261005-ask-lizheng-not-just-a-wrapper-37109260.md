---
id: "circle-37109260"
title: "复盘「问问立正」：放下对产品的执念，听AI的，反而找到了自己的价值"
source_type: "community-post"
source_url: "https://www.superlinear.academy/c/share-your-projects/ask-lizheng-not-just-a-wrapper"
published_at: "2026-10-05T05:19:25.540Z"
updated_at: "2026-10-05T14:51:12.653Z"
snapshot_at: "2026-12-02"
community_space: "Share Your Projects"
community_space_slug: "share-your-projects"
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
attribution_note: "发布于立正账号；发布归属不证明文字全部由本人亲笔撰写。引用、访谈嘉宾、社区提问与案例归相应作者／说话人；其中的他人主张不能直接算作立正立场。"
source_family: "https://www.superlinear.academy/c/share-your-projects/ask-lizheng-not-just-a-wrapper"
language: "zh"
source_context: "Dated published post or reply; preserve the distinction between publisher, narrator, and quoted contributor."
text_coverage: "excerpt"
english_edition_url: "https://yuzheng.substack.com/p/an-archive-should-be-able-to-answer"
---

<!-- provenance:start -->
> Attribution / 归属：发布于立正账号；发布归属不证明文字全部由本人亲笔撰写。引用、访谈嘉宾、社区提问与案例归相应作者／说话人；其中的他人主张不能直接算作立正立场。
<!-- provenance:end -->

# 复盘「问问立正」：放下对产品的执念，听AI的，反而找到了自己的价值

> [原文节选](https://www.superlinear.academy/c/share-your-projects/ask-lizheng-not-just-a-wrapper) · 2026-10-05 · [作者的相关英文文章](https://yuzheng.substack.com/p/an-archive-should-be-able-to-answer)

[问问立正](https://ask.lizheng.ai/)是我10月1日上线的AI问答：回答只从我讲过、写过的东西里来，每一段都能点回原文。

这其实是我一直想要的：一个能搜我自己过去内容的工具。别人问我任何问题，我都能把以前的文章和视频翻出来，视频还能精确到哪一分哪一秒。

〔…〕

## 一开始，我觉得它就是个套壳

8月底，社区里有人问：能不能做一个「立正 Skill」，回答问题的时候，顺便推荐我讲过的文章和视频。

我当时没做。我觉得这种问答就是在模型外面套个壳，价值不大，所以只把这些年的文章和视频字幕整理成[立正 Open Context](https://www.superlinear.academy/c/tools/lizheng-context)，放到GitHub上，让想做的人自己拿去做。

后来我觉得不能这么想：放在GitHub上的资料，大多数人是用不了的。我也知道国内有人做过类似的东西，花了很长时间也没做好，反而觉得我们有机会。9月30日下午5点开工，第二天中午上线。

## 我没写提示词，只是一路帮AI解开卡点

这么快，不是因为我写了多厉害的提示词。**问问立正的system prompt，我根本没写。**鸭哥在讲[context infra](https://www.superlinear.academy/c/ai-resources/context-infrastructure)的文章里说过，「改一下system prompt就让AI瞬间懂你」这条捷径，从原理上就走不通。我和鸭哥常说，用AI没那么复杂，关键是不断给它unblock：它卡在哪儿，就把它缺的东西递过去。

这次它最缺的，是我的东西和用这些东西的方法，两样都是现成的。
