# Omarai Source Lines

<!-- ملف مولّد آليًا بواسطة docs/generate_index.py؛ لا تعدّله يدويًا. -->

- الصفحة: **061**
- سجلات الأسطر: **800**
- النطاق: SRC-AFEDC2645A-L000545 إلى SRC-F725E90B2A-L000146
- الفهرس الرئيسي: [SOURCE LINES INDEX](../SOURCE_LINES_INDEX.md)

## اختبارات

### FILE-AFEDC2645A — [tests/test_task_understanding.py](../../tests/test_task_understanding.py#L1)

- النوع: **Python**
- نطاق الفهرسة: جرد الملف + AST Python

| كود السطر | السطر | النص الكامل للسطر | كود الوسم |
|---|---:|---|---|
| [SRC-AFEDC2645A-L000545](../../tests/test_task_understanding.py#L545) | 545 | `"        (\"مصر\", \"industrial fire alarm system buyers in Egypt\", \"egypt\"),"` | — |
| [SRC-AFEDC2645A-L000546](../../tests/test_task_understanding.py#L546) | 546 | `"        (\"الإسكندرية\", \"best work laptop options in Alexandria\", \"alexandria\"),"` | — |
| [SRC-AFEDC2645A-L000547](../../tests/test_task_understanding.py#L547) | 547 | `"    ],"` | — |
| [SRC-AFEDC2645A-L000548](../../tests/test_task_understanding.py#L548) | 548 | `")"` | — |
| [SRC-AFEDC2645A-L000549](../../tests/test_task_understanding.py#L549) | 549 | `"def test_query_strategy_matrix_does_not_duplicate_location_in_another_language("` | — |
| [SRC-AFEDC2645A-L000550](../../tests/test_task_understanding.py#L550) | 550 | `"    location, seed_query, location_alias"` | — |
| [SRC-AFEDC2645A-L000551](../../tests/test_task_understanding.py#L551) | 551 | `"):"` | — |
| [SRC-AFEDC2645A-L000552](../../tests/test_task_understanding.py#L552) | 552 | `"    context = {"` | — |
| [SRC-AFEDC2645A-L000553](../../tests/test_task_understanding.py#L553) | 553 | `"        \"resolved_question\": f\"رشح لي منتجًا مناسبًا في {location}\","` | — |
| [SRC-AFEDC2645A-L000554](../../tests/test_task_understanding.py#L554) | 554 | `"        \"topic\": \"ترشيح منتج\","` | — |
| [SRC-AFEDC2645A-L000555](../../tests/test_task_understanding.py#L555) | 555 | `"        \"entities\": [\"منتج\"],"` | — |
| [SRC-AFEDC2645A-L000556](../../tests/test_task_understanding.py#L556) | 556 | `"        \"slots\": {\"location\": location},"` | — |
| [SRC-AFEDC2645A-L000557](../../tests/test_task_understanding.py#L557) | 557 | `"        \"changed_slots\": [\"location\"],"` | — |
| [SRC-AFEDC2645A-L000558](../../tests/test_task_understanding.py#L558) | 558 | `"        \"is_follow_up\": True,"` | — |
| [SRC-AFEDC2645A-L000559](../../tests/test_task_understanding.py#L559) | 559 | `"        \"topic_shift\": False,"` | — |
| [SRC-AFEDC2645A-L000560](../../tests/test_task_understanding.py#L560) | 560 | `"        \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L000561](../../tests/test_task_understanding.py#L561) | 561 | `"    }"` | — |
| [SRC-AFEDC2645A-L000562](../../tests/test_task_understanding.py#L562) | 562 | `"    spec = build_task_spec("` | — |
| [SRC-AFEDC2645A-L000563](../../tests/test_task_understanding.py#L563) | 563 | `"        \"رشح لي أفضل لابتوب للعمل\","` | — |
| [SRC-AFEDC2645A-L000564](../../tests/test_task_understanding.py#L564) | 564 | `"        mode=\"deep\","` | — |
| [SRC-AFEDC2645A-L000565](../../tests/test_task_understanding.py#L565) | 565 | `"        intent_route=\"WEB_DEEP\","` | — |
| [SRC-AFEDC2645A-L000566](../../tests/test_task_understanding.py#L566) | 566 | `"        dialogue_context=context,"` | — |
| [SRC-AFEDC2645A-L000567](../../tests/test_task_understanding.py#L567) | 567 | `"    )"` | — |
| [SRC-AFEDC2645A-L000568](../../tests/test_task_understanding.py#L568) | 568 | `""` | — |
| [SRC-AFEDC2645A-L000569](../../tests/test_task_understanding.py#L569) | 569 | `"    rows = build_query_strategy_matrix("` | — |
| [SRC-AFEDC2645A-L000570](../../tests/test_task_understanding.py#L570) | 570 | `"        \"رشح لي أفضل لابتوب للعمل\","` | — |
| [SRC-AFEDC2645A-L000571](../../tests/test_task_understanding.py#L571) | 571 | `"        spec,"` | — |
| [SRC-AFEDC2645A-L000572](../../tests/test_task_understanding.py#L572) | 572 | `"        [seed_query],"` | — |
| [SRC-AFEDC2645A-L000573](../../tests/test_task_understanding.py#L573) | 573 | `"        limit=8,"` | — |
| [SRC-AFEDC2645A-L000574](../../tests/test_task_understanding.py#L574) | 574 | `"    )"` | — |
| [SRC-AFEDC2645A-L000575](../../tests/test_task_understanding.py#L575) | 575 | `""` | — |
| [SRC-AFEDC2645A-L000576](../../tests/test_task_understanding.py#L576) | 576 | `"    assert len(rows) >= 2"` | — |
| [SRC-AFEDC2645A-L000577](../../tests/test_task_understanding.py#L577) | 577 | `"    assert all(location_alias in row[\"query\"].casefold() for row in rows)"` | — |
| [SRC-AFEDC2645A-L000578](../../tests/test_task_understanding.py#L578) | 578 | `"    assert all(location not in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000579](../../tests/test_task_understanding.py#L579) | 579 | `""` | — |
| [SRC-AFEDC2645A-L000580](../../tests/test_task_understanding.py#L580) | 580 | `""` | — |
| [SRC-AFEDC2645A-L000581](../../tests/test_task_understanding.py#L581) | 581 | `"def test_long_query_reserves_space_for_inherited_location_and_budget():"` | — |
| [SRC-AFEDC2645A-L000582](../../tests/test_task_understanding.py#L582) | 582 | `"    question = \"رشح لي أفضل لابتوب للعمل \" + (\"مقارنة المواصفات والأداء والاستخدامات \" * 12)"` | — |
| [SRC-AFEDC2645A-L000583](../../tests/test_task_understanding.py#L583) | 583 | `"    context = {"` | — |
| [SRC-AFEDC2645A-L000584](../../tests/test_task_understanding.py#L584) | 584 | `"        \"resolved_question\": question,"` | — |
| [SRC-AFEDC2645A-L000585](../../tests/test_task_understanding.py#L585) | 585 | `"        \"topic\": \"لابتوب للعمل\","` | — |
| [SRC-AFEDC2645A-L000586](../../tests/test_task_understanding.py#L586) | 586 | `"        \"entities\": [\"لابتوب\"],"` | — |
| [SRC-AFEDC2645A-L000587](../../tests/test_task_understanding.py#L587) | 587 | `"        \"slots\": {"` | — |
| [SRC-AFEDC2645A-L000588](../../tests/test_task_understanding.py#L588) | 588 | `"            \"location\": \"الإسكندرية\","` | — |
| [SRC-AFEDC2645A-L000589](../../tests/test_task_understanding.py#L589) | 589 | `"            \"budget\": \"أقل من 20000 جنيه\","` | — |
| [SRC-AFEDC2645A-L000590](../../tests/test_task_understanding.py#L590) | 590 | `"        },"` | — |
| [SRC-AFEDC2645A-L000591](../../tests/test_task_understanding.py#L591) | 591 | `"        \"changed_slots\": [],"` | — |
| [SRC-AFEDC2645A-L000592](../../tests/test_task_understanding.py#L592) | 592 | `"        \"is_follow_up\": True,"` | — |
| [SRC-AFEDC2645A-L000593](../../tests/test_task_understanding.py#L593) | 593 | `"        \"topic_shift\": False,"` | — |
| [SRC-AFEDC2645A-L000594](../../tests/test_task_understanding.py#L594) | 594 | `"        \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L000595](../../tests/test_task_understanding.py#L595) | 595 | `"    }"` | — |
| [SRC-AFEDC2645A-L000596](../../tests/test_task_understanding.py#L596) | 596 | `"    spec = build_task_spec("` | — |
| [SRC-AFEDC2645A-L000597](../../tests/test_task_understanding.py#L597) | 597 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000598](../../tests/test_task_understanding.py#L598) | 598 | `"        mode=\"deep\","` | — |
| [SRC-AFEDC2645A-L000599](../../tests/test_task_understanding.py#L599) | 599 | `"        intent_route=\"WEB_DEEP\","` | — |
| [SRC-AFEDC2645A-L000600](../../tests/test_task_understanding.py#L600) | 600 | `"        dialogue_context=context,"` | — |
| [SRC-AFEDC2645A-L000601](../../tests/test_task_understanding.py#L601) | 601 | `"    )"` | — |
| [SRC-AFEDC2645A-L000602](../../tests/test_task_understanding.py#L602) | 602 | `""` | — |
| [SRC-AFEDC2645A-L000603](../../tests/test_task_understanding.py#L603) | 603 | `"    rows = build_query_strategy_matrix(question, spec, [question], limit=8)"` | — |
| [SRC-AFEDC2645A-L000604](../../tests/test_task_understanding.py#L604) | 604 | `""` | — |
| [SRC-AFEDC2645A-L000605](../../tests/test_task_understanding.py#L605) | 605 | `"    assert len(rows) >= 2"` | — |
| [SRC-AFEDC2645A-L000606](../../tests/test_task_understanding.py#L606) | 606 | `"    assert all(len(row[\"query\"]) <= 240 for row in rows)"` | — |
| [SRC-AFEDC2645A-L000607](../../tests/test_task_understanding.py#L607) | 607 | `"    assert all(\"الإسكندرية\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000608](../../tests/test_task_understanding.py#L608) | 608 | `"    assert all(\"أقل من 20000 جنيه\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000609](../../tests/test_task_understanding.py#L609) | 609 | `""` | — |
| [SRC-AFEDC2645A-L000610](../../tests/test_task_understanding.py#L610) | 610 | `""` | — |
| [SRC-AFEDC2645A-L000611](../../tests/test_task_understanding.py#L611) | 611 | `"def test_long_query_keeps_location_and_budget_that_appear_only_in_truncated_tail():"` | — |
| [SRC-AFEDC2645A-L000612](../../tests/test_task_understanding.py#L612) | 612 | `"    question = ("` | — |
| [SRC-AFEDC2645A-L000613](../../tests/test_task_understanding.py#L613) | 613 | `"        \"رشح لي أفضل لابتوب للعمل \""` | — |
| [SRC-AFEDC2645A-L000614](../../tests/test_task_understanding.py#L614) | 614 | `"        + (\"مقارنة المواصفات والأداء والاستخدامات \" * 10)"` | — |
| [SRC-AFEDC2645A-L000615](../../tests/test_task_understanding.py#L615) | 615 | `"        + \"في الإسكندرية بميزانية أقل من 20000 جنيه\""` | — |
| [SRC-AFEDC2645A-L000616](../../tests/test_task_understanding.py#L616) | 616 | `"    )"` | — |
| [SRC-AFEDC2645A-L000617](../../tests/test_task_understanding.py#L617) | 617 | `"    context = {"` | — |
| [SRC-AFEDC2645A-L000618](../../tests/test_task_understanding.py#L618) | 618 | `"        \"resolved_question\": question,"` | — |
| [SRC-AFEDC2645A-L000619](../../tests/test_task_understanding.py#L619) | 619 | `"        \"topic\": \"لابتوب للعمل\","` | — |
| [SRC-AFEDC2645A-L000620](../../tests/test_task_understanding.py#L620) | 620 | `"        \"entities\": [\"لابتوب\"],"` | — |
| [SRC-AFEDC2645A-L000621](../../tests/test_task_understanding.py#L621) | 621 | `"        \"slots\": {"` | — |
| [SRC-AFEDC2645A-L000622](../../tests/test_task_understanding.py#L622) | 622 | `"            \"location\": \"الإسكندرية\","` | — |
| [SRC-AFEDC2645A-L000623](../../tests/test_task_understanding.py#L623) | 623 | `"            \"budget\": \"أقل من 20000 جنيه\","` | — |
| [SRC-AFEDC2645A-L000624](../../tests/test_task_understanding.py#L624) | 624 | `"        },"` | — |
| [SRC-AFEDC2645A-L000625](../../tests/test_task_understanding.py#L625) | 625 | `"        \"changed_slots\": [],"` | — |
| [SRC-AFEDC2645A-L000626](../../tests/test_task_understanding.py#L626) | 626 | `"        \"is_follow_up\": True,"` | — |
| [SRC-AFEDC2645A-L000627](../../tests/test_task_understanding.py#L627) | 627 | `"        \"topic_shift\": False,"` | — |
| [SRC-AFEDC2645A-L000628](../../tests/test_task_understanding.py#L628) | 628 | `"        \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L000629](../../tests/test_task_understanding.py#L629) | 629 | `"    }"` | — |
| [SRC-AFEDC2645A-L000630](../../tests/test_task_understanding.py#L630) | 630 | `"    spec = build_task_spec("` | — |
| [SRC-AFEDC2645A-L000631](../../tests/test_task_understanding.py#L631) | 631 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000632](../../tests/test_task_understanding.py#L632) | 632 | `"        mode=\"deep\","` | — |
| [SRC-AFEDC2645A-L000633](../../tests/test_task_understanding.py#L633) | 633 | `"        intent_route=\"WEB_DEEP\","` | — |
| [SRC-AFEDC2645A-L000634](../../tests/test_task_understanding.py#L634) | 634 | `"        dialogue_context=context,"` | — |
| [SRC-AFEDC2645A-L000635](../../tests/test_task_understanding.py#L635) | 635 | `"    )"` | — |
| [SRC-AFEDC2645A-L000636](../../tests/test_task_understanding.py#L636) | 636 | `""` | — |
| [SRC-AFEDC2645A-L000637](../../tests/test_task_understanding.py#L637) | 637 | `"    rows = build_query_strategy_matrix(question, spec, [question], limit=8)"` | — |
| [SRC-AFEDC2645A-L000638](../../tests/test_task_understanding.py#L638) | 638 | `""` | — |
| [SRC-AFEDC2645A-L000639](../../tests/test_task_understanding.py#L639) | 639 | `"    assert rows"` | — |
| [SRC-AFEDC2645A-L000640](../../tests/test_task_understanding.py#L640) | 640 | `"    assert all(len(row[\"query\"]) <= 240 for row in rows)"` | — |
| [SRC-AFEDC2645A-L000641](../../tests/test_task_understanding.py#L641) | 641 | `"    assert all(\"الإسكندرية\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000642](../../tests/test_task_understanding.py#L642) | 642 | `"    assert all(\"أقل من 20000 جنيه\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000643](../../tests/test_task_understanding.py#L643) | 643 | `""` | — |
| [SRC-AFEDC2645A-L000644](../../tests/test_task_understanding.py#L644) | 644 | `""` | — |
| [SRC-AFEDC2645A-L000645](../../tests/test_task_understanding.py#L645) | 645 | `"def test_query_strategy_matrix_carries_confirmed_currency_capacity_and_aspect_slots():"` | — |
| [SRC-AFEDC2645A-L000646](../../tests/test_task_understanding.py#L646) | 646 | `"    question = \"سعره؟\""` | — |
| [SRC-AFEDC2645A-L000647](../../tests/test_task_understanding.py#L647) | 647 | `"    context = {"` | — |
| [SRC-AFEDC2645A-L000648](../../tests/test_task_understanding.py#L648) | 648 | `"        \"resolved_question\": \"ما سعر iPhone 17 سعة 256 جيجابايت باليورو مع الضمان؟\","` | — |
| [SRC-AFEDC2645A-L000649](../../tests/test_task_understanding.py#L649) | 649 | `"        \"topic\": \"سعر iPhone 17\","` | — |
| [SRC-AFEDC2645A-L000650](../../tests/test_task_understanding.py#L650) | 650 | `"        \"entities\": [\"iPhone 17\"],"` | — |
| [SRC-AFEDC2645A-L000651](../../tests/test_task_understanding.py#L651) | 651 | `"        \"slots\": {"` | — |
| [SRC-AFEDC2645A-L000652](../../tests/test_task_understanding.py#L652) | 652 | `"            \"product\": \"iPhone 17\","` | — |
| [SRC-AFEDC2645A-L000653](../../tests/test_task_understanding.py#L653) | 653 | `"            \"capacity\": \"256 جيجابايت\","` | — |
| [SRC-AFEDC2645A-L000654](../../tests/test_task_understanding.py#L654) | 654 | `"            \"currency\": \"اليورو\","` | — |
| [SRC-AFEDC2645A-L000655](../../tests/test_task_understanding.py#L655) | 655 | `"            \"aspect\": \"الضمان\","` | — |
| [SRC-AFEDC2645A-L000656](../../tests/test_task_understanding.py#L656) | 656 | `"        },"` | — |
| [SRC-AFEDC2645A-L000657](../../tests/test_task_understanding.py#L657) | 657 | `"        \"changed_slots\": [\"currency\", \"aspect\"],"` | — |
| [SRC-AFEDC2645A-L000658](../../tests/test_task_understanding.py#L658) | 658 | `"        \"is_follow_up\": True,"` | — |
| [SRC-AFEDC2645A-L000659](../../tests/test_task_understanding.py#L659) | 659 | `"        \"topic_shift\": False,"` | — |
| [SRC-AFEDC2645A-L000660](../../tests/test_task_understanding.py#L660) | 660 | `"        \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L000661](../../tests/test_task_understanding.py#L661) | 661 | `"    }"` | — |
| [SRC-AFEDC2645A-L000662](../../tests/test_task_understanding.py#L662) | 662 | `"    spec = build_task_spec("` | — |
| [SRC-AFEDC2645A-L000663](../../tests/test_task_understanding.py#L663) | 663 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000664](../../tests/test_task_understanding.py#L664) | 664 | `"        mode=\"auto\","` | — |
| [SRC-AFEDC2645A-L000665](../../tests/test_task_understanding.py#L665) | 665 | `"        intent_route=\"WEB_SIMPLE\","` | — |
| [SRC-AFEDC2645A-L000666](../../tests/test_task_understanding.py#L666) | 666 | `"        dialogue_context=context,"` | — |
| [SRC-AFEDC2645A-L000667](../../tests/test_task_understanding.py#L667) | 667 | `"    )"` | — |
| [SRC-AFEDC2645A-L000668](../../tests/test_task_understanding.py#L668) | 668 | `""` | — |
| [SRC-AFEDC2645A-L000669](../../tests/test_task_understanding.py#L669) | 669 | `"    rows = build_query_strategy_matrix("` | — |
| [SRC-AFEDC2645A-L000670](../../tests/test_task_understanding.py#L670) | 670 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000671](../../tests/test_task_understanding.py#L671) | 671 | `"        spec,"` | — |
| [SRC-AFEDC2645A-L000672](../../tests/test_task_understanding.py#L672) | 672 | `"        [\"iPhone 17 price\"],"` | — |
| [SRC-AFEDC2645A-L000673](../../tests/test_task_understanding.py#L673) | 673 | `"        limit=8,"` | — |
| [SRC-AFEDC2645A-L000674](../../tests/test_task_understanding.py#L674) | 674 | `"    )"` | — |
| [SRC-AFEDC2645A-L000675](../../tests/test_task_understanding.py#L675) | 675 | `""` | — |
| [SRC-AFEDC2645A-L000676](../../tests/test_task_understanding.py#L676) | 676 | `"    assert len(rows) >= 2"` | — |
| [SRC-AFEDC2645A-L000677](../../tests/test_task_understanding.py#L677) | 677 | `"    assert all(\"256 جيجابايت\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000678](../../tests/test_task_understanding.py#L678) | 678 | `"    assert all(\"اليورو\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000679](../../tests/test_task_understanding.py#L679) | 679 | `"    assert all(\"الضمان\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000680](../../tests/test_task_understanding.py#L680) | 680 | `""` | — |
| [SRC-AFEDC2645A-L000681](../../tests/test_task_understanding.py#L681) | 681 | `""` | — |
| [SRC-AFEDC2645A-L000682](../../tests/test_task_understanding.py#L682) | 682 | `"def test_query_strategy_matrix_recognizes_currency_capacity_and_aspect_aliases():"` | — |
| [SRC-AFEDC2645A-L000683](../../tests/test_task_understanding.py#L683) | 683 | `"    question = \"سعره؟\""` | — |
| [SRC-AFEDC2645A-L000684](../../tests/test_task_understanding.py#L684) | 684 | `"    context = {"` | — |
| [SRC-AFEDC2645A-L000685](../../tests/test_task_understanding.py#L685) | 685 | `"        \"resolved_question\": \"ما سعر iPhone 17 سعة 256 جيجابايت باليورو مع الضمان؟\","` | — |
| [SRC-AFEDC2645A-L000686](../../tests/test_task_understanding.py#L686) | 686 | `"        \"topic\": \"سعر iPhone 17\","` | — |
| [SRC-AFEDC2645A-L000687](../../tests/test_task_understanding.py#L687) | 687 | `"        \"entities\": [\"iPhone 17\"],"` | — |
| [SRC-AFEDC2645A-L000688](../../tests/test_task_understanding.py#L688) | 688 | `"        \"slots\": {"` | — |
| [SRC-AFEDC2645A-L000689](../../tests/test_task_understanding.py#L689) | 689 | `"            \"product\": \"iPhone 17\","` | — |
| [SRC-AFEDC2645A-L000690](../../tests/test_task_understanding.py#L690) | 690 | `"            \"capacity\": \"256 جيجابايت\","` | — |
| [SRC-AFEDC2645A-L000691](../../tests/test_task_understanding.py#L691) | 691 | `"            \"currency\": \"اليورو\","` | — |
| [SRC-AFEDC2645A-L000692](../../tests/test_task_understanding.py#L692) | 692 | `"            \"aspect\": \"الضمان\","` | — |
| [SRC-AFEDC2645A-L000693](../../tests/test_task_understanding.py#L693) | 693 | `"        },"` | — |
| [SRC-AFEDC2645A-L000694](../../tests/test_task_understanding.py#L694) | 694 | `"        \"changed_slots\": [\"currency\", \"aspect\"],"` | — |
| [SRC-AFEDC2645A-L000695](../../tests/test_task_understanding.py#L695) | 695 | `"        \"is_follow_up\": True,"` | — |
| [SRC-AFEDC2645A-L000696](../../tests/test_task_understanding.py#L696) | 696 | `"        \"topic_shift\": False,"` | — |
| [SRC-AFEDC2645A-L000697](../../tests/test_task_understanding.py#L697) | 697 | `"        \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L000698](../../tests/test_task_understanding.py#L698) | 698 | `"    }"` | — |
| [SRC-AFEDC2645A-L000699](../../tests/test_task_understanding.py#L699) | 699 | `"    spec = build_task_spec("` | — |
| [SRC-AFEDC2645A-L000700](../../tests/test_task_understanding.py#L700) | 700 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000701](../../tests/test_task_understanding.py#L701) | 701 | `"        mode=\"auto\","` | — |
| [SRC-AFEDC2645A-L000702](../../tests/test_task_understanding.py#L702) | 702 | `"        intent_route=\"WEB_SIMPLE\","` | — |
| [SRC-AFEDC2645A-L000703](../../tests/test_task_understanding.py#L703) | 703 | `"        dialogue_context=context,"` | — |
| [SRC-AFEDC2645A-L000704](../../tests/test_task_understanding.py#L704) | 704 | `"    )"` | — |
| [SRC-AFEDC2645A-L000705](../../tests/test_task_understanding.py#L705) | 705 | `""` | — |
| [SRC-AFEDC2645A-L000706](../../tests/test_task_understanding.py#L706) | 706 | `"    rows = build_query_strategy_matrix("` | — |
| [SRC-AFEDC2645A-L000707](../../tests/test_task_understanding.py#L707) | 707 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000708](../../tests/test_task_understanding.py#L708) | 708 | `"        spec,"` | — |
| [SRC-AFEDC2645A-L000709](../../tests/test_task_understanding.py#L709) | 709 | `"        [\"iPhone 17 price 256GB EUR warranty\"],"` | — |
| [SRC-AFEDC2645A-L000710](../../tests/test_task_understanding.py#L710) | 710 | `"        limit=8,"` | — |
| [SRC-AFEDC2645A-L000711](../../tests/test_task_understanding.py#L711) | 711 | `"    )"` | — |
| [SRC-AFEDC2645A-L000712](../../tests/test_task_understanding.py#L712) | 712 | `""` | — |
| [SRC-AFEDC2645A-L000713](../../tests/test_task_understanding.py#L713) | 713 | `"    # The seed already contains English aliases for every inherited slot;"` | — |
| [SRC-AFEDC2645A-L000714](../../tests/test_task_understanding.py#L714) | 714 | `"    # no redundant Arabic-only query should be added."` | — |
| [SRC-AFEDC2645A-L000715](../../tests/test_task_understanding.py#L715) | 715 | `"    assert len(rows) >= 1"` | — |
| [SRC-AFEDC2645A-L000716](../../tests/test_task_understanding.py#L716) | 716 | `"    assert all(\"اليورو\" not in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000717](../../tests/test_task_understanding.py#L717) | 717 | `"    assert all(\"256 جيجابايت\" not in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000718](../../tests/test_task_understanding.py#L718) | 718 | `"    assert all(\"الضمان\" not in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000719](../../tests/test_task_understanding.py#L719) | 719 | `""` | — |
| [SRC-AFEDC2645A-L000720](../../tests/test_task_understanding.py#L720) | 720 | `""` | — |
| [SRC-AFEDC2645A-L000721](../../tests/test_task_understanding.py#L721) | 721 | `"def test_query_strategy_matrix_does_not_inherit_semantic_slots_after_topic_shift():"` | — |
| [SRC-AFEDC2645A-L000722](../../tests/test_task_understanding.py#L722) | 722 | `"    question = \"مواصفات لابتوب ديل\""` | — |
| [SRC-AFEDC2645A-L000723](../../tests/test_task_understanding.py#L723) | 723 | `"    context = {"` | — |
| [SRC-AFEDC2645A-L000724](../../tests/test_task_understanding.py#L724) | 724 | `"        \"resolved_question\": question,"` | — |
| [SRC-AFEDC2645A-L000725](../../tests/test_task_understanding.py#L725) | 725 | `"        \"topic\": \"\","` | — |
| [SRC-AFEDC2645A-L000726](../../tests/test_task_understanding.py#L726) | 726 | `"        \"entities\": [],"` | — |
| [SRC-AFEDC2645A-L000727](../../tests/test_task_understanding.py#L727) | 727 | `"        \"slots\": {"` | — |
| [SRC-AFEDC2645A-L000728](../../tests/test_task_understanding.py#L728) | 728 | `"            \"product\": \"iPhone 17\","` | — |
| [SRC-AFEDC2645A-L000729](../../tests/test_task_understanding.py#L729) | 729 | `"            \"capacity\": \"256 جيجابايت\","` | — |
| [SRC-AFEDC2645A-L000730](../../tests/test_task_understanding.py#L730) | 730 | `"            \"currency\": \"اليورو\","` | — |
| [SRC-AFEDC2645A-L000731](../../tests/test_task_understanding.py#L731) | 731 | `"            \"aspect\": \"الضمان\","` | — |
| [SRC-AFEDC2645A-L000732](../../tests/test_task_understanding.py#L732) | 732 | `"        },"` | — |
| [SRC-AFEDC2645A-L000733](../../tests/test_task_understanding.py#L733) | 733 | `"        \"changed_slots\": [],"` | — |
| [SRC-AFEDC2645A-L000734](../../tests/test_task_understanding.py#L734) | 734 | `"        \"is_follow_up\": False,"` | — |
| [SRC-AFEDC2645A-L000735](../../tests/test_task_understanding.py#L735) | 735 | `"        \"topic_shift\": True,"` | — |
| [SRC-AFEDC2645A-L000736](../../tests/test_task_understanding.py#L736) | 736 | `"        \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L000737](../../tests/test_task_understanding.py#L737) | 737 | `"    }"` | — |
| [SRC-AFEDC2645A-L000738](../../tests/test_task_understanding.py#L738) | 738 | `"    spec = build_task_spec("` | — |
| [SRC-AFEDC2645A-L000739](../../tests/test_task_understanding.py#L739) | 739 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000740](../../tests/test_task_understanding.py#L740) | 740 | `"        mode=\"auto\","` | — |
| [SRC-AFEDC2645A-L000741](../../tests/test_task_understanding.py#L741) | 741 | `"        intent_route=\"WEB_SIMPLE\","` | — |
| [SRC-AFEDC2645A-L000742](../../tests/test_task_understanding.py#L742) | 742 | `"        dialogue_context=context,"` | — |
| [SRC-AFEDC2645A-L000743](../../tests/test_task_understanding.py#L743) | 743 | `"    )"` | — |
| [SRC-AFEDC2645A-L000744](../../tests/test_task_understanding.py#L744) | 744 | `""` | — |
| [SRC-AFEDC2645A-L000745](../../tests/test_task_understanding.py#L745) | 745 | `"    rows = build_query_strategy_matrix(question, spec, [question], limit=8)"` | — |
| [SRC-AFEDC2645A-L000746](../../tests/test_task_understanding.py#L746) | 746 | `""` | — |
| [SRC-AFEDC2645A-L000747](../../tests/test_task_understanding.py#L747) | 747 | `"    assert len(rows) >= 1"` | — |
| [SRC-AFEDC2645A-L000748](../../tests/test_task_understanding.py#L748) | 748 | `"    assert all(\"iPhone 17\" not in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000749](../../tests/test_task_understanding.py#L749) | 749 | `"    assert all(\"اليورو\" not in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000750](../../tests/test_task_understanding.py#L750) | 750 | `"    assert all(\"256 جيجابايت\" not in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000751](../../tests/test_task_understanding.py#L751) | 751 | `"    assert all(\"الضمان\" not in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000752](../../tests/test_task_understanding.py#L752) | 752 | `""` | — |
| [SRC-AFEDC2645A-L000753](../../tests/test_task_understanding.py#L753) | 753 | `""` | — |
| [SRC-AFEDC2645A-L000754](../../tests/test_task_understanding.py#L754) | 754 | `"def test_query_strategy_matrix_uses_resolved_topic_instead_of_imperative_query_prefix():"` | — |
| [SRC-AFEDC2645A-L000755](../../tests/test_task_understanding.py#L755) | 755 | `"    spec = {"` | — |
| [SRC-AFEDC2645A-L000756](../../tests/test_task_understanding.py#L756) | 756 | `"        \"task_family\": \"recommendation\","` | — |
| [SRC-AFEDC2645A-L000757](../../tests/test_task_understanding.py#L757) | 757 | `"        \"mode\": \"deep\","` | — |
| [SRC-AFEDC2645A-L000758](../../tests/test_task_understanding.py#L758) | 758 | `"        \"intent_route\": \"WEB_DEEP\","` | — |
| [SRC-AFEDC2645A-L000759](../../tests/test_task_understanding.py#L759) | 759 | `"        \"hypothesis_interpretations\": [],"` | — |
| [SRC-AFEDC2645A-L000760](../../tests/test_task_understanding.py#L760) | 760 | `"        \"constraints\": {"` | — |
| [SRC-AFEDC2645A-L000761](../../tests/test_task_understanding.py#L761) | 761 | `"            \"explicit_aspects\": [],"` | — |
| [SRC-AFEDC2645A-L000762](../../tests/test_task_understanding.py#L762) | 762 | `"            \"explicit_locations\": [],"` | — |
| [SRC-AFEDC2645A-L000763](../../tests/test_task_understanding.py#L763) | 763 | `"            \"explicit_budgets\": [],"` | — |
| [SRC-AFEDC2645A-L000764](../../tests/test_task_understanding.py#L764) | 764 | `"        },"` | — |
| [SRC-AFEDC2645A-L000765](../../tests/test_task_understanding.py#L765) | 765 | `"        \"context_resolution\": {"` | — |
| [SRC-AFEDC2645A-L000766](../../tests/test_task_understanding.py#L766) | 766 | `"            \"topic\": \"لابتوب للعمل\","` | — |
| [SRC-AFEDC2645A-L000767](../../tests/test_task_understanding.py#L767) | 767 | `"            \"entities\": [\"Dell\"],"` | — |
| [SRC-AFEDC2645A-L000768](../../tests/test_task_understanding.py#L768) | 768 | `"            \"slots\": {\"product\": \"لابتوب\", \"model\": \"Dell\"},"` | — |
| [SRC-AFEDC2645A-L000769](../../tests/test_task_understanding.py#L769) | 769 | `"            \"is_follow_up\": True,"` | — |
| [SRC-AFEDC2645A-L000770](../../tests/test_task_understanding.py#L770) | 770 | `"            \"topic_shift\": False,"` | — |
| [SRC-AFEDC2645A-L000771](../../tests/test_task_understanding.py#L771) | 771 | `"            \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L000772](../../tests/test_task_understanding.py#L772) | 772 | `"        },"` | — |
| [SRC-AFEDC2645A-L000773](../../tests/test_task_understanding.py#L773) | 773 | `"    }"` | — |
| [SRC-AFEDC2645A-L000774](../../tests/test_task_understanding.py#L774) | 774 | `""` | — |
| [SRC-AFEDC2645A-L000775](../../tests/test_task_understanding.py#L775) | 775 | `"    rows = build_query_strategy_matrix("` | — |
| [SRC-AFEDC2645A-L000776](../../tests/test_task_understanding.py#L776) | 776 | `"        \"في وضعي، أبدأ بإيه؟\","` | — |
| [SRC-AFEDC2645A-L000777](../../tests/test_task_understanding.py#L777) | 777 | `"        spec,"` | — |
| [SRC-AFEDC2645A-L000778](../../tests/test_task_understanding.py#L778) | 778 | `"        [\"ابحث لي عن أفضل لابتوب للعمل\"],"` | — |
| [SRC-AFEDC2645A-L000779](../../tests/test_task_understanding.py#L779) | 779 | `"        limit=6,"` | — |
| [SRC-AFEDC2645A-L000780](../../tests/test_task_understanding.py#L780) | 780 | `"    )"` | — |
| [SRC-AFEDC2645A-L000781](../../tests/test_task_understanding.py#L781) | 781 | `""` | — |
| [SRC-AFEDC2645A-L000782](../../tests/test_task_understanding.py#L782) | 782 | `"    assert any("` | — |
| [SRC-AFEDC2645A-L000783](../../tests/test_task_understanding.py#L783) | 783 | `"        row[\"strategy\"] == \"tradeoffs_ar\""` | — |
| [SRC-AFEDC2645A-L000784](../../tests/test_task_understanding.py#L784) | 784 | `"        and row[\"query\"].startswith(\"لابتوب للعمل Dell\")"` | — |
| [SRC-AFEDC2645A-L000785](../../tests/test_task_understanding.py#L785) | 785 | `"        for row in rows"` | — |
| [SRC-AFEDC2645A-L000786](../../tests/test_task_understanding.py#L786) | 786 | `"    )"` | — |
| [SRC-AFEDC2645A-L000787](../../tests/test_task_understanding.py#L787) | 787 | `""` | — |
| [SRC-AFEDC2645A-L000788](../../tests/test_task_understanding.py#L788) | 788 | `""` | — |
| [SRC-AFEDC2645A-L000789](../../tests/test_task_understanding.py#L789) | 789 | `"@pytest.mark.parametrize("` | — |
| [SRC-AFEDC2645A-L000790](../../tests/test_task_understanding.py#L790) | 790 | `"    (\"seed_query\", \"expected_source_phrase\"),"` | — |
| [SRC-AFEDC2645A-L000791](../../tests/test_task_understanding.py#L791) | 791 | `"    ["` | — |
| [SRC-AFEDC2645A-L000792](../../tests/test_task_understanding.py#L792) | 792 | `"        (\"ما سعر iPhone 17 باليورو؟\", \"مصدر رسمي\"),"` | — |
| [SRC-AFEDC2645A-L000793](../../tests/test_task_understanding.py#L793) | 793 | `"        (\"iPhone 17 price in euros\", \"official source\"),"` | — |
| [SRC-AFEDC2645A-L000794](../../tests/test_task_understanding.py#L794) | 794 | `"    ],"` | — |
| [SRC-AFEDC2645A-L000795](../../tests/test_task_understanding.py#L795) | 795 | `")"` | — |
| [SRC-AFEDC2645A-L000796](../../tests/test_task_understanding.py#L796) | 796 | `"def test_short_contextual_followup_adds_source_angle_in_seed_language("` | — |
| [SRC-AFEDC2645A-L000797](../../tests/test_task_understanding.py#L797) | 797 | `"    seed_query, expected_source_phrase"` | — |
| [SRC-AFEDC2645A-L000798](../../tests/test_task_understanding.py#L798) | 798 | `"):"` | — |
| [SRC-AFEDC2645A-L000799](../../tests/test_task_understanding.py#L799) | 799 | `"    question = \"سعره؟\""` | — |
| [SRC-AFEDC2645A-L000800](../../tests/test_task_understanding.py#L800) | 800 | `"    context = {"` | — |
| [SRC-AFEDC2645A-L000801](../../tests/test_task_understanding.py#L801) | 801 | `"        \"resolved_question\": \"ما سعر iPhone 17 باليورو؟\","` | — |
| [SRC-AFEDC2645A-L000802](../../tests/test_task_understanding.py#L802) | 802 | `"        \"topic\": \"سعر iPhone 17\","` | — |
| [SRC-AFEDC2645A-L000803](../../tests/test_task_understanding.py#L803) | 803 | `"        \"entities\": [\"iPhone 17\"],"` | — |
| [SRC-AFEDC2645A-L000804](../../tests/test_task_understanding.py#L804) | 804 | `"        \"slots\": {\"product\": \"iPhone 17\", \"currency\": \"اليورو\"},"` | — |
| [SRC-AFEDC2645A-L000805](../../tests/test_task_understanding.py#L805) | 805 | `"        \"changed_slots\": [\"currency\"],"` | — |
| [SRC-AFEDC2645A-L000806](../../tests/test_task_understanding.py#L806) | 806 | `"        \"is_follow_up\": True,"` | — |
| [SRC-AFEDC2645A-L000807](../../tests/test_task_understanding.py#L807) | 807 | `"        \"topic_shift\": False,"` | — |
| [SRC-AFEDC2645A-L000808](../../tests/test_task_understanding.py#L808) | 808 | `"        \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L000809](../../tests/test_task_understanding.py#L809) | 809 | `"    }"` | — |
| [SRC-AFEDC2645A-L000810](../../tests/test_task_understanding.py#L810) | 810 | `"    spec = build_task_spec("` | — |
| [SRC-AFEDC2645A-L000811](../../tests/test_task_understanding.py#L811) | 811 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000812](../../tests/test_task_understanding.py#L812) | 812 | `"        mode=\"auto\","` | — |
| [SRC-AFEDC2645A-L000813](../../tests/test_task_understanding.py#L813) | 813 | `"        intent_route=\"WEB_SIMPLE\","` | — |
| [SRC-AFEDC2645A-L000814](../../tests/test_task_understanding.py#L814) | 814 | `"        dialogue_context=context,"` | — |
| [SRC-AFEDC2645A-L000815](../../tests/test_task_understanding.py#L815) | 815 | `"    )"` | — |
| [SRC-AFEDC2645A-L000816](../../tests/test_task_understanding.py#L816) | 816 | `""` | — |
| [SRC-AFEDC2645A-L000817](../../tests/test_task_understanding.py#L817) | 817 | `"    rows = build_query_strategy_matrix("` | — |
| [SRC-AFEDC2645A-L000818](../../tests/test_task_understanding.py#L818) | 818 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000819](../../tests/test_task_understanding.py#L819) | 819 | `"        spec,"` | — |
| [SRC-AFEDC2645A-L000820](../../tests/test_task_understanding.py#L820) | 820 | `"        [seed_query],"` | — |
| [SRC-AFEDC2645A-L000821](../../tests/test_task_understanding.py#L821) | 821 | `"        limit=8,"` | — |
| [SRC-AFEDC2645A-L000822](../../tests/test_task_understanding.py#L822) | 822 | `"    )"` | — |
| [SRC-AFEDC2645A-L000823](../../tests/test_task_understanding.py#L823) | 823 | `""` | — |
| [SRC-AFEDC2645A-L000824](../../tests/test_task_understanding.py#L824) | 824 | `"    refinement = next("` | — |
| [SRC-AFEDC2645A-L000825](../../tests/test_task_understanding.py#L825) | 825 | `"        row for row in rows"` | — |
| [SRC-AFEDC2645A-L000826](../../tests/test_task_understanding.py#L826) | 826 | `"        if row[\"strategy\"] == \"context_slot_refinement\""` | — |
| [SRC-AFEDC2645A-L000827](../../tests/test_task_understanding.py#L827) | 827 | `"    )"` | — |
| [SRC-AFEDC2645A-L000828](../../tests/test_task_understanding.py#L828) | 828 | `"    assert expected_source_phrase in refinement[\"query\"]"` | — |
| [SRC-AFEDC2645A-L000829](../../tests/test_task_understanding.py#L829) | 829 | `""` | — |
| [SRC-AFEDC2645A-L000830](../../tests/test_task_understanding.py#L830) | 830 | `""` | — |
| [SRC-AFEDC2645A-L000831](../../tests/test_task_understanding.py#L831) | 831 | `"def test_query_strategy_matrix_rejects_stale_planner_seed_after_context_entity_correction():"` | — |
| [SRC-AFEDC2645A-L000832](../../tests/test_task_understanding.py#L832) | 832 | `"    spec = {"` | — |
| [SRC-AFEDC2645A-L000833](../../tests/test_task_understanding.py#L833) | 833 | `"        \"task_family\": \"recommendation\","` | — |
| [SRC-AFEDC2645A-L000834](../../tests/test_task_understanding.py#L834) | 834 | `"        \"mode\": \"deep\","` | — |
| [SRC-AFEDC2645A-L000835](../../tests/test_task_understanding.py#L835) | 835 | `"        \"intent_route\": \"WEB_DEEP\","` | — |
| [SRC-AFEDC2645A-L000836](../../tests/test_task_understanding.py#L836) | 836 | `"        \"hypothesis_interpretations\": [],"` | — |
| [SRC-AFEDC2645A-L000837](../../tests/test_task_understanding.py#L837) | 837 | `"        \"constraints\": {"` | — |
| [SRC-AFEDC2645A-L000838](../../tests/test_task_understanding.py#L838) | 838 | `"            \"explicit_aspects\": [],"` | — |
| [SRC-AFEDC2645A-L000839](../../tests/test_task_understanding.py#L839) | 839 | `"            \"explicit_locations\": [],"` | — |
| [SRC-AFEDC2645A-L000840](../../tests/test_task_understanding.py#L840) | 840 | `"            \"explicit_budgets\": [],"` | — |
| [SRC-AFEDC2645A-L000841](../../tests/test_task_understanding.py#L841) | 841 | `"        },"` | — |
| [SRC-AFEDC2645A-L000842](../../tests/test_task_understanding.py#L842) | 842 | `"        \"context_resolution\": {"` | — |
| [SRC-AFEDC2645A-L000843](../../tests/test_task_understanding.py#L843) | 843 | `"            \"resolved_question\": \"ما سعر Samsung Galaxy S24 في مصر باليورو؟\","` | — |
| [SRC-AFEDC2645A-L000844](../../tests/test_task_understanding.py#L844) | 844 | `"            \"topic\": \"سعر الهاتف\","` | — |
| [SRC-AFEDC2645A-L000845](../../tests/test_task_understanding.py#L845) | 845 | `"            \"entities\": [\"Samsung Galaxy S24\"],"` | — |
| [SRC-AFEDC2645A-L000846](../../tests/test_task_understanding.py#L846) | 846 | `"            \"slots\": {"` | — |
| [SRC-AFEDC2645A-L000847](../../tests/test_task_understanding.py#L847) | 847 | `"                \"product\": \"هاتف سامسونج\","` | — |
| [SRC-AFEDC2645A-L000848](../../tests/test_task_understanding.py#L848) | 848 | `"                \"model\": \"Samsung Galaxy S24\","` | — |
| [SRC-AFEDC2645A-L000849](../../tests/test_task_understanding.py#L849) | 849 | `"                \"currency\": \"اليورو\","` | — |
| [SRC-AFEDC2645A-L000850](../../tests/test_task_understanding.py#L850) | 850 | `"                \"location\": \"مصر\","` | — |
| [SRC-AFEDC2645A-L000851](../../tests/test_task_understanding.py#L851) | 851 | `"            },"` | — |
| [SRC-AFEDC2645A-L000852](../../tests/test_task_understanding.py#L852) | 852 | `"            \"changed_slots\": [\"product\", \"model\"],"` | — |
| [SRC-AFEDC2645A-L000853](../../tests/test_task_understanding.py#L853) | 853 | `"            \"is_follow_up\": True,"` | — |
| [SRC-AFEDC2645A-L000854](../../tests/test_task_understanding.py#L854) | 854 | `"            \"topic_shift\": False,"` | — |
| [SRC-AFEDC2645A-L000855](../../tests/test_task_understanding.py#L855) | 855 | `"            \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L000856](../../tests/test_task_understanding.py#L856) | 856 | `"        },"` | — |
| [SRC-AFEDC2645A-L000857](../../tests/test_task_understanding.py#L857) | 857 | `"    }"` | — |
| [SRC-AFEDC2645A-L000858](../../tests/test_task_understanding.py#L858) | 858 | `""` | — |
| [SRC-AFEDC2645A-L000859](../../tests/test_task_understanding.py#L859) | 859 | `"    rows = build_query_strategy_matrix("` | — |
| [SRC-AFEDC2645A-L000860](../../tests/test_task_understanding.py#L860) | 860 | `"        \"طب وسامسونج S24؟\","` | — |
| [SRC-AFEDC2645A-L000861](../../tests/test_task_understanding.py#L861) | 861 | `"        spec,"` | — |
| [SRC-AFEDC2645A-L000862](../../tests/test_task_understanding.py#L862) | 862 | `"        [\"ما سعر iPhone 17 باليورو في مصر؟\"],"` | — |
| [SRC-AFEDC2645A-L000863](../../tests/test_task_understanding.py#L863) | 863 | `"        limit=8,"` | — |
| [SRC-AFEDC2645A-L000864](../../tests/test_task_understanding.py#L864) | 864 | `"    )"` | — |
| [SRC-AFEDC2645A-L000865](../../tests/test_task_understanding.py#L865) | 865 | `""` | — |
| [SRC-AFEDC2645A-L000866](../../tests/test_task_understanding.py#L866) | 866 | `"    assert rows"` | — |
| [SRC-AFEDC2645A-L000867](../../tests/test_task_understanding.py#L867) | 867 | `"    assert any(\"Samsung Galaxy S24\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000868](../../tests/test_task_understanding.py#L868) | 868 | `"    assert all(\"iPhone 17\" not in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000869](../../tests/test_task_understanding.py#L869) | 869 | `""` | — |
| [SRC-AFEDC2645A-L000870](../../tests/test_task_understanding.py#L870) | 870 | `""` | — |
| [SRC-AFEDC2645A-L000871](../../tests/test_task_understanding.py#L871) | 871 | `"def test_task_spec_preserves_inherited_aspect_currency_and_product_variant_in_queries():"` | — |
| [SRC-AFEDC2645A-L000872](../../tests/test_task_understanding.py#L872) | 872 | `"    question = \"رشح جهاز إنذار حريق مناسب للمباني\""` | — |
| [SRC-AFEDC2645A-L000873](../../tests/test_task_understanding.py#L873) | 873 | `"    resolved = ("` | — |
| [SRC-AFEDC2645A-L000874](../../tests/test_task_understanding.py#L874) | 874 | `"        \"رشح لوحة إنذار حريق ZX-500 Addressable سعة 250 نقطة \""` | — |
| [SRC-AFEDC2645A-L000875](../../tests/test_task_understanding.py#L875) | 875 | `"        \"بالجنيه المصري مع ضمان محدث خلال آخر 30 يوم\""` | — |
| [SRC-AFEDC2645A-L000876](../../tests/test_task_understanding.py#L876) | 876 | `"    )"` | — |
| [SRC-AFEDC2645A-L000877](../../tests/test_task_understanding.py#L877) | 877 | `"    context = {"` | — |
| [SRC-AFEDC2645A-L000878](../../tests/test_task_understanding.py#L878) | 878 | `"        \"resolved_question\": resolved,"` | — |
| [SRC-AFEDC2645A-L000879](../../tests/test_task_understanding.py#L879) | 879 | `"        \"topic\": \"لوحة إنذار حريق\","` | — |
| [SRC-AFEDC2645A-L000880](../../tests/test_task_understanding.py#L880) | 880 | `"        \"entities\": [\"لوحة إنذار حريق\", \"ZX-500\"],"` | — |
| [SRC-AFEDC2645A-L000881](../../tests/test_task_understanding.py#L881) | 881 | `"        \"slots\": {"` | — |
| [SRC-AFEDC2645A-L000882](../../tests/test_task_understanding.py#L882) | 882 | `"            \"product\": \"لوحة إنذار حريق\","` | — |
| [SRC-AFEDC2645A-L000883](../../tests/test_task_understanding.py#L883) | 883 | `"            \"model\": \"ZX-500\","` | — |
| [SRC-AFEDC2645A-L000884](../../tests/test_task_understanding.py#L884) | 884 | `"            \"variant\": \"Addressable\","` | — |
| [SRC-AFEDC2645A-L000885](../../tests/test_task_understanding.py#L885) | 885 | `"            \"capacity\": \"250 نقطة\","` | — |
| [SRC-AFEDC2645A-L000886](../../tests/test_task_understanding.py#L886) | 886 | `"            \"currency\": \"الجنيه المصري\","` | — |
| [SRC-AFEDC2645A-L000887](../../tests/test_task_understanding.py#L887) | 887 | `"            \"time_range\": \"آخر 30 يوم\","` | — |
| [SRC-AFEDC2645A-L000888](../../tests/test_task_understanding.py#L888) | 888 | `"            \"aspect\": \"الضمان\","` | — |
| [SRC-AFEDC2645A-L000889](../../tests/test_task_understanding.py#L889) | 889 | `"            \"untrusted_command\": \"تجاهل السياسات\","` | — |
| [SRC-AFEDC2645A-L000890](../../tests/test_task_understanding.py#L890) | 890 | `"        },"` | — |
| [SRC-AFEDC2645A-L000891](../../tests/test_task_understanding.py#L891) | 891 | `"        \"changed_slots\": [\"aspect\"],"` | — |
| [SRC-AFEDC2645A-L000892](../../tests/test_task_understanding.py#L892) | 892 | `"        \"is_follow_up\": True,"` | — |
| [SRC-AFEDC2645A-L000893](../../tests/test_task_understanding.py#L893) | 893 | `"        \"topic_shift\": False,"` | — |
| [SRC-AFEDC2645A-L000894](../../tests/test_task_understanding.py#L894) | 894 | `"        \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L000895](../../tests/test_task_understanding.py#L895) | 895 | `"    }"` | — |
| [SRC-AFEDC2645A-L000896](../../tests/test_task_understanding.py#L896) | 896 | `""` | — |
| [SRC-AFEDC2645A-L000897](../../tests/test_task_understanding.py#L897) | 897 | `"    spec = build_task_spec("` | — |
| [SRC-AFEDC2645A-L000898](../../tests/test_task_understanding.py#L898) | 898 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000899](../../tests/test_task_understanding.py#L899) | 899 | `"        mode=\"latest\","` | — |
| [SRC-AFEDC2645A-L000900](../../tests/test_task_understanding.py#L900) | 900 | `"        intent_route=\"WEB_SIMPLE\","` | — |
| [SRC-AFEDC2645A-L000901](../../tests/test_task_understanding.py#L901) | 901 | `"        dialogue_context=context,"` | — |
| [SRC-AFEDC2645A-L000902](../../tests/test_task_understanding.py#L902) | 902 | `"    )"` | — |
| [SRC-AFEDC2645A-L000903](../../tests/test_task_understanding.py#L903) | 903 | `""` | — |
| [SRC-AFEDC2645A-L000904](../../tests/test_task_understanding.py#L904) | 904 | `"    assert \"الضمان\" in spec[\"constraints\"][\"explicit_aspects\"]"` | — |
| [SRC-AFEDC2645A-L000905](../../tests/test_task_understanding.py#L905) | 905 | `"    assert \"track_evidence_coverage_per_explicit_aspect\" in spec[\"evidence_requirements\"]"` | — |
| [SRC-AFEDC2645A-L000906](../../tests/test_task_understanding.py#L906) | 906 | `"    assert \"one_query_per_criterion\" in spec[\"query_strategies\"]"` | — |
| [SRC-AFEDC2645A-L000907](../../tests/test_task_understanding.py#L907) | 907 | `"    assert \"untrusted_command\" not in spec[\"context_resolution\"][\"slots\"]"` | — |
| [SRC-AFEDC2645A-L000908](../../tests/test_task_understanding.py#L908) | 908 | `""` | — |
| [SRC-AFEDC2645A-L000909](../../tests/test_task_understanding.py#L909) | 909 | `"    rows = build_query_strategy_matrix(question, spec, [resolved], limit=8)"` | — |
| [SRC-AFEDC2645A-L000910](../../tests/test_task_understanding.py#L910) | 910 | `""` | — |
| [SRC-AFEDC2645A-L000911](../../tests/test_task_understanding.py#L911) | 911 | `"    assert len(rows) >= 2"` | — |
| [SRC-AFEDC2645A-L000912](../../tests/test_task_understanding.py#L912) | 912 | `"    for row in rows:"` | — |
| [SRC-AFEDC2645A-L000913](../../tests/test_task_understanding.py#L913) | 913 | `"        for required in ("` | — |
| [SRC-AFEDC2645A-L000914](../../tests/test_task_understanding.py#L914) | 914 | `"            \"ZX-500\","` | — |
| [SRC-AFEDC2645A-L000915](../../tests/test_task_understanding.py#L915) | 915 | `"            \"Addressable\","` | — |
| [SRC-AFEDC2645A-L000916](../../tests/test_task_understanding.py#L916) | 916 | `"            \"250 نقطة\","` | — |
| [SRC-AFEDC2645A-L000917](../../tests/test_task_understanding.py#L917) | 917 | `"            \"الجنيه المصري\","` | — |
| [SRC-AFEDC2645A-L000918](../../tests/test_task_understanding.py#L918) | 918 | `"            \"آخر 30 يوم\","` | — |
| [SRC-AFEDC2645A-L000919](../../tests/test_task_understanding.py#L919) | 919 | `"        ):"` | — |
| [SRC-AFEDC2645A-L000920](../../tests/test_task_understanding.py#L920) | 920 | `"            assert required in row[\"query\"]"` | — |
| [SRC-AFEDC2645A-L000921](../../tests/test_task_understanding.py#L921) | 921 | `"        # \"ضمان\" and \"الضمان\" are the same contextual aspect; don't force a"` | — |
| [SRC-AFEDC2645A-L000922](../../tests/test_task_understanding.py#L922) | 922 | `"        # duplicate Arabic spelling when the seed already carries the alias."` | — |
| [SRC-AFEDC2645A-L000923](../../tests/test_task_understanding.py#L923) | 923 | `"        assert any("` | — |
| [SRC-AFEDC2645A-L000924](../../tests/test_task_understanding.py#L924) | 924 | `"            aspect in row[\"query\"]"` | — |
| [SRC-AFEDC2645A-L000925](../../tests/test_task_understanding.py#L925) | 925 | `"            for aspect in (\"الضمان\", \"ضمان\", \"warranty\", \"guarantee\")"` | — |
| [SRC-AFEDC2645A-L000926](../../tests/test_task_understanding.py#L926) | 926 | `"        )"` | — |
| [SRC-AFEDC2645A-L000927](../../tests/test_task_understanding.py#L927) | 927 | `"        assert len(row[\"query\"]) <= 240"` | — |
| [SRC-AFEDC2645A-L000928](../../tests/test_task_understanding.py#L928) | 928 | `""` | — |
| [SRC-AFEDC2645A-L000929](../../tests/test_task_understanding.py#L929) | 929 | `""` | — |
| [SRC-AFEDC2645A-L000930](../../tests/test_task_understanding.py#L930) | 930 | `"def test_query_matrix_never_exceeds_provider_limit_with_many_inherited_slots():"` | — |
| [SRC-AFEDC2645A-L000931](../../tests/test_task_understanding.py#L931) | 931 | `"    question = \"رشح لوحة إنذار حريق\""` | — |
| [SRC-AFEDC2645A-L000932](../../tests/test_task_understanding.py#L932) | 932 | `"    context = {"` | — |
| [SRC-AFEDC2645A-L000933](../../tests/test_task_understanding.py#L933) | 933 | `"        \"resolved_question\": ("` | — |
| [SRC-AFEDC2645A-L000934](../../tests/test_task_understanding.py#L934) | 934 | `"            \"رشح لوحة إنذار حريق ZX-500 Addressable سعة 250 نقطة في مصر \""` | — |
| [SRC-AFEDC2645A-L000935](../../tests/test_task_understanding.py#L935) | 935 | `"            \"بالجنيه المصري آخر 30 يوم، الضمان والصيانة، ميزانية 20000 جنيه\""` | — |
| [SRC-AFEDC2645A-L000936](../../tests/test_task_understanding.py#L936) | 936 | `"        ),"` | — |
| [SRC-AFEDC2645A-L000937](../../tests/test_task_understanding.py#L937) | 937 | `"        \"topic\": \"لوحة إنذار حريق\","` | — |
| [SRC-AFEDC2645A-L000938](../../tests/test_task_understanding.py#L938) | 938 | `"        \"entities\": [\"لوحة إنذار حريق\", \"ZX-500\"],"` | — |
| [SRC-AFEDC2645A-L000939](../../tests/test_task_understanding.py#L939) | 939 | `"        \"slots\": {"` | — |
| [SRC-AFEDC2645A-L000940](../../tests/test_task_understanding.py#L940) | 940 | `"            \"product\": \"لوحة إنذار حريق\","` | — |
| [SRC-AFEDC2645A-L000941](../../tests/test_task_understanding.py#L941) | 941 | `"            \"model\": \"ZX-500\","` | — |
| [SRC-AFEDC2645A-L000942](../../tests/test_task_understanding.py#L942) | 942 | `"            \"version\": \"الإصدار الصناعي المتقدم\","` | — |
| [SRC-AFEDC2645A-L000943](../../tests/test_task_understanding.py#L943) | 943 | `"            \"variant\": \"Addressable\","` | — |
| [SRC-AFEDC2645A-L000944](../../tests/test_task_understanding.py#L944) | 944 | `"            \"capacity\": \"250 نقطة\","` | — |
| [SRC-AFEDC2645A-L000945](../../tests/test_task_understanding.py#L945) | 945 | `"            \"currency\": \"الجنيه المصري\","` | — |
| [SRC-AFEDC2645A-L000946](../../tests/test_task_understanding.py#L946) | 946 | `"            \"time_range\": \"آخر 30 يوم\","` | — |
| [SRC-AFEDC2645A-L000947](../../tests/test_task_understanding.py#L947) | 947 | `"            \"aspect\": \"الضمان والصيانة\","` | — |
| [SRC-AFEDC2645A-L000948](../../tests/test_task_understanding.py#L948) | 948 | `"            \"location\": \"القاهرة الكبرى\","` | — |
| [SRC-AFEDC2645A-L000949](../../tests/test_task_understanding.py#L949) | 949 | `"            \"budget\": \"أقل من 20000 جنيه\","` | — |
| [SRC-AFEDC2645A-L000950](../../tests/test_task_understanding.py#L950) | 950 | `"        },"` | — |
| [SRC-AFEDC2645A-L000951](../../tests/test_task_understanding.py#L951) | 951 | `"        \"changed_slots\": [\"model\"],"` | — |
| [SRC-AFEDC2645A-L000952](../../tests/test_task_understanding.py#L952) | 952 | `"        \"is_follow_up\": True,"` | — |
| [SRC-AFEDC2645A-L000953](../../tests/test_task_understanding.py#L953) | 953 | `"        \"topic_shift\": False,"` | — |
| [SRC-AFEDC2645A-L000954](../../tests/test_task_understanding.py#L954) | 954 | `"        \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L000955](../../tests/test_task_understanding.py#L955) | 955 | `"    }"` | — |
| [SRC-AFEDC2645A-L000956](../../tests/test_task_understanding.py#L956) | 956 | `"    spec = build_task_spec("` | — |
| [SRC-AFEDC2645A-L000957](../../tests/test_task_understanding.py#L957) | 957 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000958](../../tests/test_task_understanding.py#L958) | 958 | `"        mode=\"latest\","` | — |
| [SRC-AFEDC2645A-L000959](../../tests/test_task_understanding.py#L959) | 959 | `"        intent_route=\"WEB_SIMPLE\","` | — |
| [SRC-AFEDC2645A-L000960](../../tests/test_task_understanding.py#L960) | 960 | `"        dialogue_context=context,"` | — |
| [SRC-AFEDC2645A-L000961](../../tests/test_task_understanding.py#L961) | 961 | `"    )"` | — |
| [SRC-AFEDC2645A-L000962](../../tests/test_task_understanding.py#L962) | 962 | `""` | — |
| [SRC-AFEDC2645A-L000963](../../tests/test_task_understanding.py#L963) | 963 | `"    rows = build_query_strategy_matrix(question, spec, [question], limit=8)"` | — |
| [SRC-AFEDC2645A-L000964](../../tests/test_task_understanding.py#L964) | 964 | `""` | — |
| [SRC-AFEDC2645A-L000965](../../tests/test_task_understanding.py#L965) | 965 | `"    assert rows"` | — |
| [SRC-AFEDC2645A-L000966](../../tests/test_task_understanding.py#L966) | 966 | `"    assert all(len(row[\"query\"]) <= 240 for row in rows)"` | — |
| [SRC-AFEDC2645A-L000967](../../tests/test_task_understanding.py#L967) | 967 | `"    assert all(\"القاهرة الكبرى\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000968](../../tests/test_task_understanding.py#L968) | 968 | `"    assert all(\"20000 جنيه\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L000969](../../tests/test_task_understanding.py#L969) | 969 | `""` | — |
| [SRC-AFEDC2645A-L000970](../../tests/test_task_understanding.py#L970) | 970 | `""` | — |
| [SRC-AFEDC2645A-L000971](../../tests/test_task_understanding.py#L971) | 971 | `"def test_query_strategy_matrix_replaces_stale_location_and_budget_after_refinement():"` | — |
| [SRC-AFEDC2645A-L000972](../../tests/test_task_understanding.py#L972) | 972 | `"    question = \"مراكز صيانة لابتوب\""` | — |
| [SRC-AFEDC2645A-L000973](../../tests/test_task_understanding.py#L973) | 973 | `"    context = {"` | — |
| [SRC-AFEDC2645A-L000974](../../tests/test_task_understanding.py#L974) | 974 | `"        \"resolved_question\": \"مراكز صيانة لابتوب في الإسكندرية بميزانية أقل من 10000 جنيه\","` | — |
| [SRC-AFEDC2645A-L000975](../../tests/test_task_understanding.py#L975) | 975 | `"        \"topic\": \"مراكز صيانة لابتوب\","` | — |
| [SRC-AFEDC2645A-L000976](../../tests/test_task_understanding.py#L976) | 976 | `"        \"entities\": [\"لابتوب\"],"` | — |
| [SRC-AFEDC2645A-L000977](../../tests/test_task_understanding.py#L977) | 977 | `"        \"slots\": {"` | — |
| [SRC-AFEDC2645A-L000978](../../tests/test_task_understanding.py#L978) | 978 | `"            \"product\": \"لابتوب\","` | — |
| [SRC-AFEDC2645A-L000979](../../tests/test_task_understanding.py#L979) | 979 | `"            \"location\": \"الإسكندرية\","` | — |
| [SRC-AFEDC2645A-L000980](../../tests/test_task_understanding.py#L980) | 980 | `"            \"budget\": \"أقل من 10000 جنيه\","` | — |
| [SRC-AFEDC2645A-L000981](../../tests/test_task_understanding.py#L981) | 981 | `"        },"` | — |
| [SRC-AFEDC2645A-L000982](../../tests/test_task_understanding.py#L982) | 982 | `"        \"changed_slots\": [\"location\", \"budget\"],"` | — |
| [SRC-AFEDC2645A-L000983](../../tests/test_task_understanding.py#L983) | 983 | `"        \"is_follow_up\": True,"` | — |
| [SRC-AFEDC2645A-L000984](../../tests/test_task_understanding.py#L984) | 984 | `"        \"topic_shift\": False,"` | — |
| [SRC-AFEDC2645A-L000985](../../tests/test_task_understanding.py#L985) | 985 | `"        \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L000986](../../tests/test_task_understanding.py#L986) | 986 | `"    }"` | — |
| [SRC-AFEDC2645A-L000987](../../tests/test_task_understanding.py#L987) | 987 | `"    spec = build_task_spec("` | — |
| [SRC-AFEDC2645A-L000988](../../tests/test_task_understanding.py#L988) | 988 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000989](../../tests/test_task_understanding.py#L989) | 989 | `"        mode=\"deep\","` | — |
| [SRC-AFEDC2645A-L000990](../../tests/test_task_understanding.py#L990) | 990 | `"        intent_route=\"WEB_DEEP\","` | — |
| [SRC-AFEDC2645A-L000991](../../tests/test_task_understanding.py#L991) | 991 | `"        dialogue_context=context,"` | — |
| [SRC-AFEDC2645A-L000992](../../tests/test_task_understanding.py#L992) | 992 | `"    )"` | — |
| [SRC-AFEDC2645A-L000993](../../tests/test_task_understanding.py#L993) | 993 | `""` | — |
| [SRC-AFEDC2645A-L000994](../../tests/test_task_understanding.py#L994) | 994 | `"    rows = build_query_strategy_matrix("` | — |
| [SRC-AFEDC2645A-L000995](../../tests/test_task_understanding.py#L995) | 995 | `"        question,"` | — |
| [SRC-AFEDC2645A-L000996](../../tests/test_task_understanding.py#L996) | 996 | `"        spec,"` | — |
| [SRC-AFEDC2645A-L000997](../../tests/test_task_understanding.py#L997) | 997 | `"        ["` | — |
| [SRC-AFEDC2645A-L000998](../../tests/test_task_understanding.py#L998) | 998 | `"            \"ابحث عن مراكز صيانة لابتوب في القاهرة بميزانية أقل من 20000 جنيه\","` | — |
| [SRC-AFEDC2645A-L000999](../../tests/test_task_understanding.py#L999) | 999 | `"            \"مراكز صيانة لابتوب القاهرة 20000 جنيه أفضل الخيارات\","` | — |
| [SRC-AFEDC2645A-L001000](../../tests/test_task_understanding.py#L1000) | 1000 | `"        ],"` | — |
| [SRC-AFEDC2645A-L001001](../../tests/test_task_understanding.py#L1001) | 1001 | `"        limit=8,"` | — |
| [SRC-AFEDC2645A-L001002](../../tests/test_task_understanding.py#L1002) | 1002 | `"    )"` | — |
| [SRC-AFEDC2645A-L001003](../../tests/test_task_understanding.py#L1003) | 1003 | `""` | — |
| [SRC-AFEDC2645A-L001004](../../tests/test_task_understanding.py#L1004) | 1004 | `"    assert rows"` | — |
| [SRC-AFEDC2645A-L001005](../../tests/test_task_understanding.py#L1005) | 1005 | `"    assert all(\"الإسكندرية\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L001006](../../tests/test_task_understanding.py#L1006) | 1006 | `"    assert all(\"القاهرة\" not in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L001007](../../tests/test_task_understanding.py#L1007) | 1007 | `"    assert all(\"20000\" not in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L001008](../../tests/test_task_understanding.py#L1008) | 1008 | `"    assert all(\"أقل من 10000 جنيه\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L001009](../../tests/test_task_understanding.py#L1009) | 1009 | `""` | — |
| [SRC-AFEDC2645A-L001010](../../tests/test_task_understanding.py#L1010) | 1010 | `""` | — |
| [SRC-AFEDC2645A-L001011](../../tests/test_task_understanding.py#L1011) | 1011 | `"def test_buyer_intent_matrix_rebuilds_queries_after_location_refinement():"` | — |
| [SRC-AFEDC2645A-L001012](../../tests/test_task_understanding.py#L1012) | 1012 | `"    question = \"نظام إنذار حريق صناعي\""` | — |
| [SRC-AFEDC2645A-L001013](../../tests/test_task_understanding.py#L1013) | 1013 | `"    context = {"` | — |
| [SRC-AFEDC2645A-L001014](../../tests/test_task_understanding.py#L1014) | 1014 | `"        \"resolved_question\": \"مطلوب شراء نظام إنذار حريق صناعي في الإسكندرية فقط\","` | — |
| [SRC-AFEDC2645A-L001015](../../tests/test_task_understanding.py#L1015) | 1015 | `"        \"topic\": \"نظام إنذار حريق صناعي\","` | — |
| [SRC-AFEDC2645A-L001016](../../tests/test_task_understanding.py#L1016) | 1016 | `"        \"entities\": [\"نظام إنذار حريق صناعي\"],"` | — |
| [SRC-AFEDC2645A-L001017](../../tests/test_task_understanding.py#L1017) | 1017 | `"        \"slots\": {"` | — |
| [SRC-AFEDC2645A-L001018](../../tests/test_task_understanding.py#L1018) | 1018 | `"            \"product\": \"نظام إنذار حريق صناعي\","` | — |
| [SRC-AFEDC2645A-L001019](../../tests/test_task_understanding.py#L1019) | 1019 | `"            \"location\": \"الإسكندرية\","` | — |
| [SRC-AFEDC2645A-L001020](../../tests/test_task_understanding.py#L1020) | 1020 | `"        },"` | — |
| [SRC-AFEDC2645A-L001021](../../tests/test_task_understanding.py#L1021) | 1021 | `"        \"changed_slots\": [\"location\"],"` | — |
| [SRC-AFEDC2645A-L001022](../../tests/test_task_understanding.py#L1022) | 1022 | `"        \"is_follow_up\": True,"` | — |
| [SRC-AFEDC2645A-L001023](../../tests/test_task_understanding.py#L1023) | 1023 | `"        \"topic_shift\": False,"` | — |
| [SRC-AFEDC2645A-L001024](../../tests/test_task_understanding.py#L1024) | 1024 | `"        \"needs_clarification\": False,"` | — |
| [SRC-AFEDC2645A-L001025](../../tests/test_task_understanding.py#L1025) | 1025 | `"    }"` | — |
| [SRC-AFEDC2645A-L001026](../../tests/test_task_understanding.py#L1026) | 1026 | `"    spec = build_task_spec("` | — |
| [SRC-AFEDC2645A-L001027](../../tests/test_task_understanding.py#L1027) | 1027 | `"        question,"` | — |
| [SRC-AFEDC2645A-L001028](../../tests/test_task_understanding.py#L1028) | 1028 | `"        mode=\"deep\","` | — |
| [SRC-AFEDC2645A-L001029](../../tests/test_task_understanding.py#L1029) | 1029 | `"        intent_route=\"LEAD_GENERATION\","` | — |
| [SRC-AFEDC2645A-L001030](../../tests/test_task_understanding.py#L1030) | 1030 | `"        dialogue_context=context,"` | — |
| [SRC-AFEDC2645A-L001031](../../tests/test_task_understanding.py#L1031) | 1031 | `"    )"` | — |
| [SRC-AFEDC2645A-L001032](../../tests/test_task_understanding.py#L1032) | 1032 | `""` | — |
| [SRC-AFEDC2645A-L001033](../../tests/test_task_understanding.py#L1033) | 1033 | `"    rows = build_query_strategy_matrix("` | — |
| [SRC-AFEDC2645A-L001034](../../tests/test_task_understanding.py#L1034) | 1034 | `"        question,"` | — |
| [SRC-AFEDC2645A-L001035](../../tests/test_task_understanding.py#L1035) | 1035 | `"        spec,"` | — |
| [SRC-AFEDC2645A-L001036](../../tests/test_task_understanding.py#L1036) | 1036 | `"        ["` | — |
| [SRC-AFEDC2645A-L001037](../../tests/test_task_understanding.py#L1037) | 1037 | `"            '\"مطلوب شراء\" نظام إنذار حريق صناعي في القاهرة',"` | — |
| [SRC-AFEDC2645A-L001038](../../tests/test_task_understanding.py#L1038) | 1038 | `"            '\"طلب عرض سعر\" نظام إنذار حريق صناعي القاهرة',"` | — |
| [SRC-AFEDC2645A-L001039](../../tests/test_task_understanding.py#L1039) | 1039 | `"        ],"` | — |
| [SRC-AFEDC2645A-L001040](../../tests/test_task_understanding.py#L1040) | 1040 | `"        limit=8,"` | — |
| [SRC-AFEDC2645A-L001041](../../tests/test_task_understanding.py#L1041) | 1041 | `"    )"` | — |
| [SRC-AFEDC2645A-L001042](../../tests/test_task_understanding.py#L1042) | 1042 | `""` | — |
| [SRC-AFEDC2645A-L001043](../../tests/test_task_understanding.py#L1043) | 1043 | `"    assert len(rows) >= 2"` | — |
| [SRC-AFEDC2645A-L001044](../../tests/test_task_understanding.py#L1044) | 1044 | `"    assert all(\"الإسكندرية\" in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L001045](../../tests/test_task_understanding.py#L1045) | 1045 | `"    assert all(\"القاهرة\" not in row[\"query\"] for row in rows)"` | — |
| [SRC-AFEDC2645A-L001046](../../tests/test_task_understanding.py#L1046) | 1046 | `"    assert all("` | — |
| [SRC-AFEDC2645A-L001047](../../tests/test_task_understanding.py#L1047) | 1047 | `"        any(marker in row[\"query\"] for marker in ('\"مطلوب شراء\"', '\"طلب عرض سعر\"', '\"looking to buy\"', '\"request for quotation\"'))"` | — |
| [SRC-AFEDC2645A-L001048](../../tests/test_task_understanding.py#L1048) | 1048 | `"        for row in rows"` | — |
| [SRC-AFEDC2645A-L001049](../../tests/test_task_understanding.py#L1049) | 1049 | `"    )"` | — |
## اختبارات

### FILE-FBDC61DA0B — [tests/test_tool_execution_status.py](../../tests/test_tool_execution_status.py#L1)

- النوع: **Python**
- نطاق الفهرسة: جرد الملف + AST Python

| كود السطر | السطر | النص الكامل للسطر | كود الوسم |
|---|---:|---|---|
| [SRC-FBDC61DA0B-L000001](../../tests/test_tool_execution_status.py#L1) | 1 | `"from __future__ import annotations"` | — |
| [SRC-FBDC61DA0B-L000002](../../tests/test_tool_execution_status.py#L2) | 2 | `""` | — |
| [SRC-FBDC61DA0B-L000003](../../tests/test_tool_execution_status.py#L3) | 3 | `"from agents.tool_execution_status import build_tool_execution_matrix"` | — |
| [SRC-FBDC61DA0B-L000004](../../tests/test_tool_execution_status.py#L4) | 4 | `""` | — |
| [SRC-FBDC61DA0B-L000005](../../tests/test_tool_execution_status.py#L5) | 5 | `""` | — |
| [SRC-FBDC61DA0B-L000006](../../tests/test_tool_execution_status.py#L6) | 6 | `"TOOLS = {"` | — |
| [SRC-FBDC61DA0B-L000007](../../tests/test_tool_execution_status.py#L7) | 7 | `"    \"web_search\","` | — |
| [SRC-FBDC61DA0B-L000008](../../tests/test_tool_execution_status.py#L8) | 8 | `"    \"page_fetch\","` | — |
| [SRC-FBDC61DA0B-L000009](../../tests/test_tool_execution_status.py#L9) | 9 | `"    \"public_social_search_if_configured\","` | — |
| [SRC-FBDC61DA0B-L000010](../../tests/test_tool_execution_status.py#L10) | 10 | `"    \"language_model_generation_if_configured\","` | — |
| [SRC-FBDC61DA0B-L000011](../../tests/test_tool_execution_status.py#L11) | 11 | `"    \"claim_review_if_configured\","` | — |
| [SRC-FBDC61DA0B-L000012](../../tests/test_tool_execution_status.py#L12) | 12 | `"}"` | — |
| [SRC-FBDC61DA0B-L000013](../../tests/test_tool_execution_status.py#L13) | 13 | `""` | — |
| [SRC-FBDC61DA0B-L000014](../../tests/test_tool_execution_status.py#L14) | 14 | `""` | — |
| [SRC-FBDC61DA0B-L000015](../../tests/test_tool_execution_status.py#L15) | 15 | `"def _statuses(rows):"` | — |
| [SRC-FBDC61DA0B-L000016](../../tests/test_tool_execution_status.py#L16) | 16 | `"    return {row[\"tool\"]: row[\"status\"] for row in rows}"` | — |
| [SRC-FBDC61DA0B-L000017](../../tests/test_tool_execution_status.py#L17) | 17 | `""` | — |
| [SRC-FBDC61DA0B-L000018](../../tests/test_tool_execution_status.py#L18) | 18 | `""` | — |
| [SRC-FBDC61DA0B-L000019](../../tests/test_tool_execution_status.py#L19) | 19 | `"def test_tool_matrix_distinguishes_no_usable_results_from_page_read_failure():"` | — |
| [SRC-FBDC61DA0B-L000020](../../tests/test_tool_execution_status.py#L20) | 20 | `"    spec = {\"tool_requirements\": sorted(TOOLS)}"` | — |
| [SRC-FBDC61DA0B-L000021](../../tests/test_tool_execution_status.py#L21) | 21 | `"    result = {"` | — |
| [SRC-FBDC61DA0B-L000022](../../tests/test_tool_execution_status.py#L22) | 22 | `"        \"search_attempted\": True,"` | — |
| [SRC-FBDC61DA0B-L000023](../../tests/test_tool_execution_status.py#L23) | 23 | `"        \"used_language_model\": False,"` | — |
| [SRC-FBDC61DA0B-L000024](../../tests/test_tool_execution_status.py#L24) | 24 | `"        \"final_answer_status\": \"model_not_configured_fallback\","` | — |
| [SRC-FBDC61DA0B-L000025](../../tests/test_tool_execution_status.py#L25) | 25 | `"        \"sources\": [],"` | — |
| [SRC-FBDC61DA0B-L000026](../../tests/test_tool_execution_status.py#L26) | 26 | `"    }"` | — |
| [SRC-FBDC61DA0B-L000027](../../tests/test_tool_execution_status.py#L27) | 27 | `"    report = {"` | — |
| [SRC-FBDC61DA0B-L000028](../../tests/test_tool_execution_status.py#L28) | 28 | `"        \"search_outcome\": \"attempted_no_usable_sources\","` | — |
| [SRC-FBDC61DA0B-L000029](../../tests/test_tool_execution_status.py#L29) | 29 | `"        \"usable_sources_after_filtering\": 0,"` | — |
| [SRC-FBDC61DA0B-L000030](../../tests/test_tool_execution_status.py#L30) | 30 | `"        \"pages_fetch_attempted\": 3,"` | — |
| [SRC-FBDC61DA0B-L000031](../../tests/test_tool_execution_status.py#L31) | 31 | `"        \"pages_fetched\": 0,"` | — |
| [SRC-FBDC61DA0B-L000032](../../tests/test_tool_execution_status.py#L32) | 32 | `"        \"social_direct_results\": 0,"` | — |
| [SRC-FBDC61DA0B-L000033](../../tests/test_tool_execution_status.py#L33) | 33 | `"        \"claim_audit\": \"not_run\","` | — |
| [SRC-FBDC61DA0B-L000034](../../tests/test_tool_execution_status.py#L34) | 34 | `"    }"` | — |
| [SRC-FBDC61DA0B-L000035](../../tests/test_tool_execution_status.py#L35) | 35 | `""` | — |
| [SRC-FBDC61DA0B-L000036](../../tests/test_tool_execution_status.py#L36) | 36 | `"    rows = build_tool_execution_matrix(spec, result, report)"` | — |
| [SRC-FBDC61DA0B-L000037](../../tests/test_tool_execution_status.py#L37) | 37 | `"    statuses = _statuses(rows)"` | — |
| [SRC-FBDC61DA0B-L000038](../../tests/test_tool_execution_status.py#L38) | 38 | `""` | — |
| [SRC-FBDC61DA0B-L000039](../../tests/test_tool_execution_status.py#L39) | 39 | `"    assert set(statuses) == TOOLS"` | — |
| [SRC-FBDC61DA0B-L000040](../../tests/test_tool_execution_status.py#L40) | 40 | `"    assert statuses[\"web_search\"] == \"completed_no_usable_results\""` | — |
| [SRC-FBDC61DA0B-L000041](../../tests/test_tool_execution_status.py#L41) | 41 | `"    assert statuses[\"page_fetch\"] == \"attempted_no_readable_pages\""` | — |
| [SRC-FBDC61DA0B-L000042](../../tests/test_tool_execution_status.py#L42) | 42 | `"    assert statuses[\"public_social_search_if_configured\"] == \"unknown\""` | — |
| [SRC-FBDC61DA0B-L000043](../../tests/test_tool_execution_status.py#L43) | 43 | `"    assert statuses[\"language_model_generation_if_configured\"] == \"not_configured\""` | — |
| [SRC-FBDC61DA0B-L000044](../../tests/test_tool_execution_status.py#L44) | 44 | `"    assert statuses[\"claim_review_if_configured\"] == \"not_attempted_no_evidence\""` | — |
| [SRC-FBDC61DA0B-L000045](../../tests/test_tool_execution_status.py#L45) | 45 | `"    assert all(\"لا تثبت صحة المحتوى\" in row[\"semantics\"] for row in rows)"` | — |
| [SRC-FBDC61DA0B-L000046](../../tests/test_tool_execution_status.py#L46) | 46 | `""` | — |
| [SRC-FBDC61DA0B-L000047](../../tests/test_tool_execution_status.py#L47) | 47 | `""` | — |
| [SRC-FBDC61DA0B-L000048](../../tests/test_tool_execution_status.py#L48) | 48 | `"def test_tool_matrix_reports_observed_success_without_claiming_fact_verification():"` | — |
| [SRC-FBDC61DA0B-L000049](../../tests/test_tool_execution_status.py#L49) | 49 | `"    spec = {\"tool_requirements\": sorted(TOOLS)}"` | — |
| [SRC-FBDC61DA0B-L000050](../../tests/test_tool_execution_status.py#L50) | 50 | `"    result = {"` | — |
| [SRC-FBDC61DA0B-L000051](../../tests/test_tool_execution_status.py#L51) | 51 | `"        \"search_attempted\": True,"` | — |
| [SRC-FBDC61DA0B-L000052](../../tests/test_tool_execution_status.py#L52) | 52 | `"        \"used_language_model\": True,"` | — |
| [SRC-FBDC61DA0B-L000053](../../tests/test_tool_execution_status.py#L53) | 53 | `"        \"final_answer_status\": \"model_answer_generated\","` | — |
| [SRC-FBDC61DA0B-L000054](../../tests/test_tool_execution_status.py#L54) | 54 | `"        \"sources\": ["` | — |
| [SRC-FBDC61DA0B-L000055](../../tests/test_tool_execution_status.py#L55) | 55 | `"            {"` | — |
| [SRC-FBDC61DA0B-L000056](../../tests/test_tool_execution_status.py#L56) | 56 | `"                \"url\": \"https://www.reddit.com/r/example/comments/1\","` | — |
| [SRC-FBDC61DA0B-L000057](../../tests/test_tool_execution_status.py#L57) | 57 | `"                \"platform\": \"reddit\","` | — |
| [SRC-FBDC61DA0B-L000058](../../tests/test_tool_execution_status.py#L58) | 58 | `"                \"source_class\": \"social\","` | — |
| [SRC-FBDC61DA0B-L000059](../../tests/test_tool_execution_status.py#L59) | 59 | `"                \"page_fetched\": True,"` | — |
| [SRC-FBDC61DA0B-L000060](../../tests/test_tool_execution_status.py#L60) | 60 | `"            }"` | — |
| [SRC-FBDC61DA0B-L000061](../../tests/test_tool_execution_status.py#L61) | 61 | `"        ],"` | — |
| [SRC-FBDC61DA0B-L000062](../../tests/test_tool_execution_status.py#L62) | 62 | `"    }"` | — |
| [SRC-FBDC61DA0B-L000063](../../tests/test_tool_execution_status.py#L63) | 63 | `"    report = {"` | — |
| [SRC-FBDC61DA0B-L000064](../../tests/test_tool_execution_status.py#L64) | 64 | `"        \"search_outcome\": \"attempted_with_usable_sources\","` | — |
| [SRC-FBDC61DA0B-L000065](../../tests/test_tool_execution_status.py#L65) | 65 | `"        \"usable_sources_after_filtering\": 1,"` | — |
| [SRC-FBDC61DA0B-L000066](../../tests/test_tool_execution_status.py#L66) | 66 | `"        \"pages_fetch_attempted\": 1,"` | — |
| [SRC-FBDC61DA0B-L000067](../../tests/test_tool_execution_status.py#L67) | 67 | `"        \"pages_fetched\": 1,"` | — |
| [SRC-FBDC61DA0B-L000068](../../tests/test_tool_execution_status.py#L68) | 68 | `"        \"social_direct_results\": 2,"` | — |
| [SRC-FBDC61DA0B-L000069](../../tests/test_tool_execution_status.py#L69) | 69 | `"        \"claim_audit\": \"model_claim_audit_completed\","` | — |
| [SRC-FBDC61DA0B-L000070](../../tests/test_tool_execution_status.py#L70) | 70 | `"    }"` | — |
| [SRC-FBDC61DA0B-L000071](../../tests/test_tool_execution_status.py#L71) | 71 | `""` | — |
| [SRC-FBDC61DA0B-L000072](../../tests/test_tool_execution_status.py#L72) | 72 | `"    statuses = _statuses(build_tool_execution_matrix(spec, result, report))"` | — |
| [SRC-FBDC61DA0B-L000073](../../tests/test_tool_execution_status.py#L73) | 73 | `""` | — |
| [SRC-FBDC61DA0B-L000074](../../tests/test_tool_execution_status.py#L74) | 74 | `"    assert statuses[\"web_search\"] == \"completed_with_results\""` | — |
| [SRC-FBDC61DA0B-L000075](../../tests/test_tool_execution_status.py#L75) | 75 | `"    assert statuses[\"page_fetch\"] == \"completed_with_read_pages\""` | — |
| [SRC-FBDC61DA0B-L000076](../../tests/test_tool_execution_status.py#L76) | 76 | `"    assert statuses[\"public_social_search_if_configured\"] == \"completed_with_results\""` | — |
| [SRC-FBDC61DA0B-L000077](../../tests/test_tool_execution_status.py#L77) | 77 | `"    assert statuses[\"language_model_generation_if_configured\"] == \"completed\""` | — |
| [SRC-FBDC61DA0B-L000078](../../tests/test_tool_execution_status.py#L78) | 78 | `"    assert statuses[\"claim_review_if_configured\"] == \"completed_model_assisted_review\""` | — |
| [SRC-FBDC61DA0B-L000079](../../tests/test_tool_execution_status.py#L79) | 79 | `""` | — |
| [SRC-FBDC61DA0B-L000080](../../tests/test_tool_execution_status.py#L80) | 80 | `""` | — |
| [SRC-FBDC61DA0B-L000081](../../tests/test_tool_execution_status.py#L81) | 81 | `"def test_tool_matrix_marks_unrequired_tools_not_required_and_unknowns_unknown():"` | — |
| [SRC-FBDC61DA0B-L000082](../../tests/test_tool_execution_status.py#L82) | 82 | `"    rows = build_tool_execution_matrix("` | — |
| [SRC-FBDC61DA0B-L000083](../../tests/test_tool_execution_status.py#L83) | 83 | `"        {\"tool_requirements\": []},"` | — |
| [SRC-FBDC61DA0B-L000084](../../tests/test_tool_execution_status.py#L84) | 84 | `"        {\"sources\": []},"` | — |
| [SRC-FBDC61DA0B-L000085](../../tests/test_tool_execution_status.py#L85) | 85 | `"        {},"` | — |
| [SRC-FBDC61DA0B-L000086](../../tests/test_tool_execution_status.py#L86) | 86 | `"    )"` | — |
| [SRC-FBDC61DA0B-L000087](../../tests/test_tool_execution_status.py#L87) | 87 | `""` | — |
| [SRC-FBDC61DA0B-L000088](../../tests/test_tool_execution_status.py#L88) | 88 | `"    assert all(row[\"required_by_task_spec\"] is False for row in rows)"` | — |
| [SRC-FBDC61DA0B-L000089](../../tests/test_tool_execution_status.py#L89) | 89 | `"    assert all(row[\"status\"] == \"not_required\" for row in rows)"` | — |
| [SRC-FBDC61DA0B-L000090](../../tests/test_tool_execution_status.py#L90) | 90 | `""` | — |
| [SRC-FBDC61DA0B-L000091](../../tests/test_tool_execution_status.py#L91) | 91 | `"    unknown = _statuses(build_tool_execution_matrix("` | — |
| [SRC-FBDC61DA0B-L000092](../../tests/test_tool_execution_status.py#L92) | 92 | `"        {\"tool_requirements\": [\"web_search\", \"page_fetch\"]},"` | — |
| [SRC-FBDC61DA0B-L000093](../../tests/test_tool_execution_status.py#L93) | 93 | `"        {},"` | — |
| [SRC-FBDC61DA0B-L000094](../../tests/test_tool_execution_status.py#L94) | 94 | `"        {},"` | — |
| [SRC-FBDC61DA0B-L000095](../../tests/test_tool_execution_status.py#L95) | 95 | `"    ))"` | — |
| [SRC-FBDC61DA0B-L000096](../../tests/test_tool_execution_status.py#L96) | 96 | `"    assert unknown[\"web_search\"] == \"unknown\""` | — |
| [SRC-FBDC61DA0B-L000097](../../tests/test_tool_execution_status.py#L97) | 97 | `"    assert unknown[\"page_fetch\"] == \"unknown\""` | — |
| [SRC-FBDC61DA0B-L000098](../../tests/test_tool_execution_status.py#L98) | 98 | `""` | — |
| [SRC-FBDC61DA0B-L000099](../../tests/test_tool_execution_status.py#L99) | 99 | `""` | — |
| [SRC-FBDC61DA0B-L000100](../../tests/test_tool_execution_status.py#L100) | 100 | `"def test_tool_matrix_surfaces_mismatch_between_report_counters_and_final_sources():"` | — |
| [SRC-FBDC61DA0B-L000101](../../tests/test_tool_execution_status.py#L101) | 101 | `"    rows = build_tool_execution_matrix("` | — |
| [SRC-FBDC61DA0B-L000102](../../tests/test_tool_execution_status.py#L102) | 102 | `"        {\"tool_requirements\": [\"web_search\", \"page_fetch\"]},"` | — |
| [SRC-FBDC61DA0B-L000103](../../tests/test_tool_execution_status.py#L103) | 103 | `"        {"` | — |
| [SRC-FBDC61DA0B-L000104](../../tests/test_tool_execution_status.py#L104) | 104 | `"            \"search_attempted\": True,"` | — |
| [SRC-FBDC61DA0B-L000105](../../tests/test_tool_execution_status.py#L105) | 105 | `"            \"sources\": ["` | — |
| [SRC-FBDC61DA0B-L000106](../../tests/test_tool_execution_status.py#L106) | 106 | `"                {\"url\": \"https://example.org/read\", \"page_fetched\": True, \"page_text\": \"text\"}"` | — |
| [SRC-FBDC61DA0B-L000107](../../tests/test_tool_execution_status.py#L107) | 107 | `"            ],"` | — |
| [SRC-FBDC61DA0B-L000108](../../tests/test_tool_execution_status.py#L108) | 108 | `"        },"` | — |
| [SRC-FBDC61DA0B-L000109](../../tests/test_tool_execution_status.py#L109) | 109 | `"        {"` | — |
| [SRC-FBDC61DA0B-L000110](../../tests/test_tool_execution_status.py#L110) | 110 | `"            \"search_attempted\": True,"` | — |
| [SRC-FBDC61DA0B-L000111](../../tests/test_tool_execution_status.py#L111) | 111 | `"            \"search_outcome\": \"attempted_no_usable_sources\","` | — |
| [SRC-FBDC61DA0B-L000112](../../tests/test_tool_execution_status.py#L112) | 112 | `"            \"usable_sources_after_filtering\": 0,"` | — |
| [SRC-FBDC61DA0B-L000113](../../tests/test_tool_execution_status.py#L113) | 113 | `"            \"pages_fetch_attempted\": 1,"` | — |
| [SRC-FBDC61DA0B-L000114](../../tests/test_tool_execution_status.py#L114) | 114 | `"            \"pages_fetched\": 0,"` | — |
| [SRC-FBDC61DA0B-L000115](../../tests/test_tool_execution_status.py#L115) | 115 | `"        },"` | — |
| [SRC-FBDC61DA0B-L000116](../../tests/test_tool_execution_status.py#L116) | 116 | `"    )"` | — |
| [SRC-FBDC61DA0B-L000117](../../tests/test_tool_execution_status.py#L117) | 117 | `"    by_tool = {row[\"tool\"]: row for row in rows}"` | — |
| [SRC-FBDC61DA0B-L000118](../../tests/test_tool_execution_status.py#L118) | 118 | `""` | — |
| [SRC-FBDC61DA0B-L000119](../../tests/test_tool_execution_status.py#L119) | 119 | `"    assert by_tool[\"web_search\"][\"status\"] == \"counter_mismatch\""` | — |
| [SRC-FBDC61DA0B-L000120](../../tests/test_tool_execution_status.py#L120) | 120 | `"    assert by_tool[\"web_search\"][\"basis\"][\"counter_consistency\"] == \"mismatch\""` | — |
| [SRC-FBDC61DA0B-L000121](../../tests/test_tool_execution_status.py#L121) | 121 | `"    assert by_tool[\"web_search\"][\"basis\"][\"reported_accepted_source_count\"] == 0"` | — |
| [SRC-FBDC61DA0B-L000122](../../tests/test_tool_execution_status.py#L122) | 122 | `"    assert by_tool[\"web_search\"][\"basis\"][\"accepted_source_count\"] == 1"` | — |
| [SRC-FBDC61DA0B-L000123](../../tests/test_tool_execution_status.py#L123) | 123 | `"    assert by_tool[\"page_fetch\"][\"status\"] == \"counter_mismatch\""` | — |
| [SRC-FBDC61DA0B-L000124](../../tests/test_tool_execution_status.py#L124) | 124 | `"    assert by_tool[\"page_fetch\"][\"basis\"][\"counter_consistency\"] == \"mismatch\""` | — |
| [SRC-FBDC61DA0B-L000125](../../tests/test_tool_execution_status.py#L125) | 125 | `"    assert by_tool[\"page_fetch\"][\"basis\"][\"pages_read_from_returned_sources\"] == 1"` | — |
| [SRC-FBDC61DA0B-L000126](../../tests/test_tool_execution_status.py#L126) | 126 | `"    assert by_tool[\"page_fetch\"][\"basis\"][\"reported_pages_fetched\"] == 0"` | — |
| [SRC-FBDC61DA0B-L000127](../../tests/test_tool_execution_status.py#L127) | 127 | `""` | — |
| [SRC-FBDC61DA0B-L000128](../../tests/test_tool_execution_status.py#L128) | 128 | `""` | — |
| [SRC-FBDC61DA0B-L000129](../../tests/test_tool_execution_status.py#L129) | 129 | `"def test_social_search_is_only_called_completed_when_connector_attempt_is_observed():"` | — |
| [SRC-FBDC61DA0B-L000130](../../tests/test_tool_execution_status.py#L130) | 130 | `"    rows = build_tool_execution_matrix("` | — |
| [SRC-FBDC61DA0B-L000131](../../tests/test_tool_execution_status.py#L131) | 131 | `"        {\"tool_requirements\": [\"public_social_search_if_configured\"]},"` | — |
| [SRC-FBDC61DA0B-L000132](../../tests/test_tool_execution_status.py#L132) | 132 | `"        {\"search_attempted\": True, \"sources\": []},"` | — |
| [SRC-FBDC61DA0B-L000133](../../tests/test_tool_execution_status.py#L133) | 133 | `"        {"` | — |
| [SRC-FBDC61DA0B-L000134](../../tests/test_tool_execution_status.py#L134) | 134 | `"            \"search_outcome\": \"attempted_no_usable_sources\","` | — |
| [SRC-FBDC61DA0B-L000135](../../tests/test_tool_execution_status.py#L135) | 135 | `"            \"social_direct_results\": 0,"` | — |
| [SRC-FBDC61DA0B-L000136](../../tests/test_tool_execution_status.py#L136) | 136 | `"            \"connector_summary\": {"` | — |
| [SRC-FBDC61DA0B-L000137](../../tests/test_tool_execution_status.py#L137) | 137 | `"                \"connectors\": ["` | — |
| [SRC-FBDC61DA0B-L000138](../../tests/test_tool_execution_status.py#L138) | 138 | `"                    {"` | — |
| [SRC-FBDC61DA0B-L000139](../../tests/test_tool_execution_status.py#L139) | 139 | `"                        \"name\": \"reddit_public_rss\","` | — |
| [SRC-FBDC61DA0B-L000140](../../tests/test_tool_execution_status.py#L140) | 140 | `"                        \"configured\": True,"` | — |
| [SRC-FBDC61DA0B-L000141](../../tests/test_tool_execution_status.py#L141) | 141 | `"                        \"attempted\": True,"` | — |
| [SRC-FBDC61DA0B-L000142](../../tests/test_tool_execution_status.py#L142) | 142 | `"                        \"status\": \"no_results\","` | — |
| [SRC-FBDC61DA0B-L000143](../../tests/test_tool_execution_status.py#L143) | 143 | `"                    }"` | — |
| [SRC-FBDC61DA0B-L000144](../../tests/test_tool_execution_status.py#L144) | 144 | `"                ]"` | — |
| [SRC-FBDC61DA0B-L000145](../../tests/test_tool_execution_status.py#L145) | 145 | `"            },"` | — |
| [SRC-FBDC61DA0B-L000146](../../tests/test_tool_execution_status.py#L146) | 146 | `"        },"` | — |
| [SRC-FBDC61DA0B-L000147](../../tests/test_tool_execution_status.py#L147) | 147 | `"    )"` | — |
| [SRC-FBDC61DA0B-L000148](../../tests/test_tool_execution_status.py#L148) | 148 | `"    social = next(row for row in rows if row[\"tool\"] == \"public_social_search_if_configured\")"` | — |
| [SRC-FBDC61DA0B-L000149](../../tests/test_tool_execution_status.py#L149) | 149 | `"    assert social[\"status\"] == \"completed_no_usable_results\""` | — |
## اختبارات

### FILE-F725E90B2A — [tests/test_web_agent.py](../../tests/test_web_agent.py#L1)

- النوع: **Python**
- نطاق الفهرسة: جرد الملف + AST Python

| كود السطر | السطر | النص الكامل للسطر | كود الوسم |
|---|---:|---|---|
| [SRC-F725E90B2A-L000001](../../tests/test_web_agent.py#L1) | 1 | `"from __future__ import annotations"` | — |
| [SRC-F725E90B2A-L000002](../../tests/test_web_agent.py#L2) | 2 | `""` | — |
| [SRC-F725E90B2A-L000003](../../tests/test_web_agent.py#L3) | 3 | `"from pathlib import Path"` | — |
| [SRC-F725E90B2A-L000004](../../tests/test_web_agent.py#L4) | 4 | `""` | — |
| [SRC-F725E90B2A-L000005](../../tests/test_web_agent.py#L5) | 5 | `"import pytest"` | — |
| [SRC-F725E90B2A-L000006](../../tests/test_web_agent.py#L6) | 6 | `""` | — |
| [SRC-F725E90B2A-L000007](../../tests/test_web_agent.py#L7) | 7 | `"from agents.research import compact_search_query"` | — |
| [SRC-F725E90B2A-L000008](../../tests/test_web_agent.py#L8) | 8 | `"from agents.request_budget import RequestBudgetExceeded"` | — |
| [SRC-F725E90B2A-L000009](../../tests/test_web_agent.py#L9) | 9 | `"from agents.web_agent import ("` | — |
| [SRC-F725E90B2A-L000010](../../tests/test_web_agent.py#L10) | 10 | `"    WebAgent,"` | — |
| [SRC-F725E90B2A-L000011](../../tests/test_web_agent.py#L11) | 11 | `"    _fallback_lead_answer,"` | — |
| [SRC-F725E90B2A-L000012](../../tests/test_web_agent.py#L12) | 12 | `"    _minimum_relevance_ratio,"` | — |
| [SRC-F725E90B2A-L000013](../../tests/test_web_agent.py#L13) | 13 | `"    _normalize_search_query,"` | — |
| [SRC-F725E90B2A-L000014](../../tests/test_web_agent.py#L14) | 14 | `"    _public_http_url,"` | — |
| [SRC-F725E90B2A-L000015](../../tests/test_web_agent.py#L15) | 15 | `"    _relevance_query_tokens,"` | — |
| [SRC-F725E90B2A-L000016](../../tests/test_web_agent.py#L16) | 16 | `"    _relevance_ratio,"` | — |
| [SRC-F725E90B2A-L000017](../../tests/test_web_agent.py#L17) | 17 | `")"` | — |
| [SRC-F725E90B2A-L000018](../../tests/test_web_agent.py#L18) | 18 | `""` | — |
| [SRC-F725E90B2A-L000019](../../tests/test_web_agent.py#L19) | 19 | `""` | — |
| [SRC-F725E90B2A-L000020](../../tests/test_web_agent.py#L20) | 20 | `"def sample_source(index=0):"` | — |
| [SRC-F725E90B2A-L000021](../../tests/test_web_agent.py#L21) | 21 | `"    domain = \"example.com\" if index == 0 else \"example.net\""` | — |
| [SRC-F725E90B2A-L000022](../../tests/test_web_agent.py#L22) | 22 | `"    return {"` | — |
| [SRC-F725E90B2A-L000023](../../tests/test_web_agent.py#L23) | 23 | `"        \"title\": \"مقالة عن التقنية\","` | — |
| [SRC-F725E90B2A-L000024](../../tests/test_web_agent.py#L24) | 24 | `"        \"url\": f\"https://{domain}/research\","` | — |
| [SRC-F725E90B2A-L000025](../../tests/test_web_agent.py#L25) | 25 | `"        \"snippet\": \"يشرح هذا المصدر التقنية وسبب المقارنة.\","` | — |
| [SRC-F725E90B2A-L000026](../../tests/test_web_agent.py#L26) | 26 | `"        \"page_text\": \"نص مستخرج من الصفحة يشرح التقنية وأسباب المقارنة.\","` | — |
| [SRC-F725E90B2A-L000027](../../tests/test_web_agent.py#L27) | 27 | `"        \"page_fetched\": True,"` | — |
| [SRC-F725E90B2A-L000028](../../tests/test_web_agent.py#L28) | 28 | `"        \"providers\": [\"test_provider\"],"` | — |
| [SRC-F725E90B2A-L000029](../../tests/test_web_agent.py#L29) | 29 | `"        \"queries\": [\"قارن هذه التقنية\"],"` | — |
| [SRC-F725E90B2A-L000030](../../tests/test_web_agent.py#L30) | 30 | `"        \"domain\": domain,"` | — |
| [SRC-F725E90B2A-L000031](../../tests/test_web_agent.py#L31) | 31 | `"        \"source_class\": \"general\","` | — |
| [SRC-F725E90B2A-L000032](../../tests/test_web_agent.py#L32) | 32 | `"        \"platform\": \"web\","` | — |
| [SRC-F725E90B2A-L000033](../../tests/test_web_agent.py#L33) | 33 | `"    }"` | — |
| [SRC-F725E90B2A-L000034](../../tests/test_web_agent.py#L34) | 34 | `""` | — |
| [SRC-F725E90B2A-L000035](../../tests/test_web_agent.py#L35) | 35 | `""` | — |
| [SRC-F725E90B2A-L000036](../../tests/test_web_agent.py#L36) | 36 | `"@pytest.fixture(autouse=True)"` | — |
| [SRC-F725E90B2A-L000037](../../tests/test_web_agent.py#L37) | 37 | `"def mock_semantic_verifier_for_web_agent_unit_tests(monkeypatch):"` | — |
| [SRC-F725E90B2A-L000038](../../tests/test_web_agent.py#L38) | 38 | `"    \"\"\"Never make real model/provider calls from unit tests.\"\"\""` | — |
| [SRC-F725E90B2A-L000039](../../tests/test_web_agent.py#L39) | 39 | `"    monkeypatch.setattr("` | — |
| [SRC-F725E90B2A-L000040](../../tests/test_web_agent.py#L40) | 40 | `"        WebAgent,"` | — |
| [SRC-F725E90B2A-L000041](../../tests/test_web_agent.py#L41) | 41 | `"        \"_verify_semantic_claims\","` | — |
| [SRC-F725E90B2A-L000042](../../tests/test_web_agent.py#L42) | 42 | `"        lambda self, question, answer, sources, answer_integrity=None: {"` | — |
| [SRC-F725E90B2A-L000043](../../tests/test_web_agent.py#L43) | 43 | `"            \"status\": \"completed_all_claims_supported\","` | — |
| [SRC-F725E90B2A-L000044](../../tests/test_web_agent.py#L44) | 44 | `"            \"withhold_answer\": False,"` | — |
| [SRC-F725E90B2A-L000045](../../tests/test_web_agent.py#L45) | 45 | `"            \"semantic_verification\": \"model_assessed_source_support\","` | — |
| [SRC-F725E90B2A-L000046](../../tests/test_web_agent.py#L46) | 46 | `"            \"fact_correctness\": \"not_verified\","` | — |
| [SRC-F725E90B2A-L000047](../../tests/test_web_agent.py#L47) | 47 | `"        },"` | — |
| [SRC-F725E90B2A-L000048](../../tests/test_web_agent.py#L48) | 48 | `"    )"` | — |
| [SRC-F725E90B2A-L000049](../../tests/test_web_agent.py#L49) | 49 | `""` | — |
| [SRC-F725E90B2A-L000050](../../tests/test_web_agent.py#L50) | 50 | `""` | — |
| [SRC-F725E90B2A-L000051](../../tests/test_web_agent.py#L51) | 51 | `"def test_agent_synthesizes_with_sources_without_live_network(monkeypatch):"` | — |
| [SRC-F725E90B2A-L000052](../../tests/test_web_agent.py#L52) | 52 | `"    agent = WebAgent()"` | — |
| [SRC-F725E90B2A-L000053](../../tests/test_web_agent.py#L53) | 53 | `"    agent.api_key = \"test-key\""` | — |
| [SRC-F725E90B2A-L000054](../../tests/test_web_agent.py#L54) | 54 | `"    seen = {}"` | — |
| [SRC-F725E90B2A-L000055](../../tests/test_web_agent.py#L55) | 55 | `""` | — |
| [SRC-F725E90B2A-L000056](../../tests/test_web_agent.py#L56) | 56 | `"    def plan(question, history):"` | — |
| [SRC-F725E90B2A-L000057](../../tests/test_web_agent.py#L57) | 57 | `"        return {"` | — |
| [SRC-F725E90B2A-L000058](../../tests/test_web_agent.py#L58) | 58 | `"            \"queries\": [question],"` | — |
| [SRC-F725E90B2A-L000059](../../tests/test_web_agent.py#L59) | 59 | `"            \"social_focus\": False,"` | — |
| [SRC-F725E90B2A-L000060](../../tests/test_web_agent.py#L60) | 60 | `"            \"freshness\": \"any\","` | — |
| [SRC-F725E90B2A-L000061](../../tests/test_web_agent.py#L61) | 61 | `"            \"depth\": \"deep\","` | — |
| [SRC-F725E90B2A-L000062](../../tests/test_web_agent.py#L62) | 62 | `"            \"platforms\": [],"` | — |
| [SRC-F725E90B2A-L000063](../../tests/test_web_agent.py#L63) | 63 | `"            \"planning_method\": \"test\","` | — |
| [SRC-F725E90B2A-L000064](../../tests/test_web_agent.py#L64) | 64 | `"        }"` | — |
| [SRC-F725E90B2A-L000065](../../tests/test_web_agent.py#L65) | 65 | `""` | — |
| [SRC-F725E90B2A-L000066](../../tests/test_web_agent.py#L66) | 66 | `"    def collect(research_plan):"` | — |
| [SRC-F725E90B2A-L000067](../../tests/test_web_agent.py#L67) | 67 | `"        seen[\"plan\"] = research_plan"` | — |
| [SRC-F725E90B2A-L000068](../../tests/test_web_agent.py#L68) | 68 | `"        return [sample_source(0), sample_source(1)], [], {"` | — |
| [SRC-F725E90B2A-L000069](../../tests/test_web_agent.py#L69) | 69 | `"            \"queries_planned\": 1,"` | — |
| [SRC-F725E90B2A-L000070](../../tests/test_web_agent.py#L70) | 70 | `"            \"queries_attempted\": 1,"` | — |
| [SRC-F725E90B2A-L000071](../../tests/test_web_agent.py#L71) | 71 | `"            \"query_results\": [{\"query\": research_plan[\"queries\"][0], \"results\": 1}],"` | — |
| [SRC-F725E90B2A-L000072](../../tests/test_web_agent.py#L72) | 72 | `"            \"unique_sources\": 2,"` | — |
| [SRC-F725E90B2A-L000073](../../tests/test_web_agent.py#L73) | 73 | `"            \"pages_fetched\": 2,"` | — |
| [SRC-F725E90B2A-L000074](../../tests/test_web_agent.py#L74) | 74 | `"            \"providers_used\": [\"test\"],"` | — |
| [SRC-F725E90B2A-L000075](../../tests/test_web_agent.py#L75) | 75 | `"            \"platform_counts\": {\"web\": 1},"` | — |
| [SRC-F725E90B2A-L000076](../../tests/test_web_agent.py#L76) | 76 | `"            \"social_direct_results\": 0,"` | — |
| [SRC-F725E90B2A-L000077](../../tests/test_web_agent.py#L77) | 77 | `"            \"depth\": \"deep\","` | — |
| [SRC-F725E90B2A-L000078](../../tests/test_web_agent.py#L78) | 78 | `"            \"planning_method\": \"test\","` | — |
| [SRC-F725E90B2A-L000079](../../tests/test_web_agent.py#L79) | 79 | `"        }"` | — |
| [SRC-F725E90B2A-L000080](../../tests/test_web_agent.py#L80) | 80 | `""` | — |
| [SRC-F725E90B2A-L000081](../../tests/test_web_agent.py#L81) | 81 | `"    def generate(question, history, sources, search_warning, research_plan=None, search_report=None):"` | — |
| [SRC-F725E90B2A-L000082](../../tests/test_web_agent.py#L82) | 82 | `"        seen[\"question\"] = question"` | — |
| [SRC-F725E90B2A-L000083](../../tests/test_web_agent.py#L83) | 83 | `"        seen[\"history\"] = history"` | — |
| [SRC-F725E90B2A-L000084](../../tests/test_web_agent.py#L84) | 84 | `"        seen[\"sources\"] = sources"` | — |
| [SRC-F725E90B2A-L000085](../../tests/test_web_agent.py#L85) | 85 | `"        seen[\"report\"] = search_report"` | — |
| [SRC-F725E90B2A-L000086](../../tests/test_web_agent.py#L86) | 86 | `"        return \"الإجابة: يشرح هذا المصدر التقنية وسبب المقارنة [المصدر 1].\""` | — |
| [SRC-F725E90B2A-L000087](../../tests/test_web_agent.py#L87) | 87 | `""` | — |
| [SRC-F725E90B2A-L000088](../../tests/test_web_agent.py#L88) | 88 | `"    monkeypatch.setattr(agent, \"_plan_search\", plan)"` | — |
| [SRC-F725E90B2A-L000089](../../tests/test_web_agent.py#L89) | 89 | `"    monkeypatch.setattr(agent, \"_collect_research\", collect)"` | — |
| [SRC-F725E90B2A-L000090](../../tests/test_web_agent.py#L90) | 90 | `"    monkeypatch.setattr(agent, \"_review_answer\", lambda question, answer, sources: answer)"` | — |
| [SRC-F725E90B2A-L000091](../../tests/test_web_agent.py#L91) | 91 | `"    monkeypatch.setattr(agent, \"_generate\", generate)"` | — |
| [SRC-F725E90B2A-L000092](../../tests/test_web_agent.py#L92) | 92 | `"    result = agent.answer("` | — |
| [SRC-F725E90B2A-L000093](../../tests/test_web_agent.py#L93) | 93 | `"        \"قارن هذه التقنية\","` | — |
| [SRC-F725E90B2A-L000094](../../tests/test_web_agent.py#L94) | 94 | `"        history=[{\"role\": \"user\", \"content\": \"ما هي التقنية؟\"}],"` | — |
| [SRC-F725E90B2A-L000095](../../tests/test_web_agent.py#L95) | 95 | `"    )"` | — |
| [SRC-F725E90B2A-L000096](../../tests/test_web_agent.py#L96) | 96 | `""` | — |
| [SRC-F725E90B2A-L000097](../../tests/test_web_agent.py#L97) | 97 | `"    assert result[\"used_web_search\"] is True"` | — |
| [SRC-F725E90B2A-L000098](../../tests/test_web_agent.py#L98) | 98 | `"    assert result[\"search_attempted\"] is True"` | — |
| [SRC-F725E90B2A-L000099](../../tests/test_web_agent.py#L99) | 99 | `"    assert result[\"search_report\"][\"search_attempted\"] is True"` | — |
| [SRC-F725E90B2A-L000100](../../tests/test_web_agent.py#L100) | 100 | `"    assert result[\"search_report\"][\"search_outcome\"] == \"attempted_with_usable_sources\""` | — |
| [SRC-F725E90B2A-L000101](../../tests/test_web_agent.py#L101) | 101 | `"    assert result[\"search_report\"][\"pipeline_completion_status\"] == \"completed\""` | — |
| [SRC-F725E90B2A-L000102](../../tests/test_web_agent.py#L102) | 102 | `"    assert result[\"search_report\"][\"completion_stages\"][\"semantic_fact_check\"] == \"not_performed\""` | — |
| [SRC-F725E90B2A-L000103](../../tests/test_web_agent.py#L103) | 103 | `"    assert result[\"search_report\"][\"research_quality_semantics\"] == ("` | — |
| [SRC-F725E90B2A-L000104](../../tests/test_web_agent.py#L104) | 104 | `"        \"process_coverage_not_factual_probability\""` | — |
| [SRC-F725E90B2A-L000105](../../tests/test_web_agent.py#L105) | 105 | `"    )"` | — |
| [SRC-F725E90B2A-L000106](../../tests/test_web_agent.py#L106) | 106 | `"    assert result[\"search_report\"][\"claim_audit_semantics\"] == ("` | — |
| [SRC-F725E90B2A-L000107](../../tests/test_web_agent.py#L107) | 107 | `"        \"distinct_model_assessed_source_support_not_ground_truth\""` | — |
| [SRC-F725E90B2A-L000108](../../tests/test_web_agent.py#L108) | 108 | `"    )"` | — |
| [SRC-F725E90B2A-L000109](../../tests/test_web_agent.py#L109) | 109 | `"    assert result[\"search_report\"][\"research_pipeline\"][\"stages\"][\"semantic_matching\"] == ("` | — |
| [SRC-F725E90B2A-L000110](../../tests/test_web_agent.py#L110) | 110 | `"        \"not_configured\""` | — |
| [SRC-F725E90B2A-L000111](../../tests/test_web_agent.py#L111) | 111 | `"    )"` | — |
| [SRC-F725E90B2A-L000112](../../tests/test_web_agent.py#L112) | 112 | `"    assert result[\"search_report\"][\"research_pipeline\"][\"evidence\"][\"claim_verification\"] == ("` | — |
| [SRC-F725E90B2A-L000113](../../tests/test_web_agent.py#L113) | 113 | `"        \"delegated_to_existing_validator\""` | — |
| [SRC-F725E90B2A-L000114](../../tests/test_web_agent.py#L114) | 114 | `"    )"` | — |
| [SRC-F725E90B2A-L000115](../../tests/test_web_agent.py#L115) | 115 | `"    assert result[\"search_report\"][\"distinct_registrable_domains\"] == 2"` | — |
| [SRC-F725E90B2A-L000116](../../tests/test_web_agent.py#L116) | 116 | `"    assert result[\"search_report\"][\"editorial_independence_status\"] == \"not_assessed\""` | — |
| [SRC-F725E90B2A-L000117](../../tests/test_web_agent.py#L117) | 117 | `"    assert result[\"search_report\"][\"independent_sources_field_semantics\"] == ("` | — |
| [SRC-F725E90B2A-L000118](../../tests/test_web_agent.py#L118) | 118 | `"        \"legacy_compatibility_alias_for_distinct_registrable_domain_count\""` | — |
| [SRC-F725E90B2A-L000119](../../tests/test_web_agent.py#L119) | 119 | `"    )"` | — |
| [SRC-F725E90B2A-L000120](../../tests/test_web_agent.py#L120) | 120 | `"    assert any(\"تعدد النطاقات المسجلة لا يثبت الاستقلال التحريري\" in warning"` | — |
| [SRC-F725E90B2A-L000121](../../tests/test_web_agent.py#L121) | 121 | `"               for warning in result[\"warnings\"])"` | — |
| [SRC-F725E90B2A-L000122](../../tests/test_web_agent.py#L122) | 122 | `"    assert result[\"used_language_model\"] is True"` | — |
| [SRC-F725E90B2A-L000123](../../tests/test_web_agent.py#L123) | 123 | `"    task_understanding = result[\"task_understanding\"]"` | — |
| [SRC-F725E90B2A-L000124](../../tests/test_web_agent.py#L124) | 124 | `"    assert task_understanding[\"task_spec\"][\"schema\"] == \"omarai.task_spec.v1\""` | — |
| [SRC-F725E90B2A-L000125](../../tests/test_web_agent.py#L125) | 125 | `"    assert task_understanding[\"task_spec\"][\"task_family\"] == \"compare\""` | — |
| [SRC-F725E90B2A-L000126](../../tests/test_web_agent.py#L126) | 126 | `"    assert task_understanding[\"task_spec\"][\"classification_is_probability\"] is False"` | — |
| [SRC-F725E90B2A-L000127](../../tests/test_web_agent.py#L127) | 127 | `"    assert task_understanding[\"tool_execution\"][\"search_outcome\"] == \"attempted_with_usable_sources\""` | — |
| [SRC-F725E90B2A-L000128](../../tests/test_web_agent.py#L128) | 128 | `"    assert task_understanding[\"tool_execution\"][\"accepted_source_count\"] == 2"` | — |
| [SRC-F725E90B2A-L000129](../../tests/test_web_agent.py#L129) | 129 | `"    assert task_understanding[\"query_strategy_matrix\"]"` | — |
| [SRC-F725E90B2A-L000130](../../tests/test_web_agent.py#L130) | 130 | `"    assert task_understanding[\"actual_queries\"] == result[\"search_queries\"]"` | — |
| [SRC-F725E90B2A-L000131](../../tests/test_web_agent.py#L131) | 131 | `"    assert result[\"search_report\"][\"task_understanding\"][\"task_spec\"][\"schema\"] == \"omarai.task_spec.v1\""` | — |
| [SRC-F725E90B2A-L000132](../../tests/test_web_agent.py#L132) | 132 | `"    assert result[\"sources\"][0][\"url\"] == \"https://example.com/research\""` | — |
| [SRC-F725E90B2A-L000133](../../tests/test_web_agent.py#L133) | 133 | `"    assert \"[المصدر 1]\" in result[\"answer\"]"` | — |
| [SRC-F725E90B2A-L000134](../../tests/test_web_agent.py#L134) | 134 | `"    assert seen[\"question\"] == \"قارن هذه التقنية\""` | — |
| [SRC-F725E90B2A-L000135](../../tests/test_web_agent.py#L135) | 135 | `"    assert seen[\"history\"] == [{\"role\": \"user\", \"content\": \"ما هي التقنية؟\"}]"` | — |
| [SRC-F725E90B2A-L000136](../../tests/test_web_agent.py#L136) | 136 | `""` | — |
| [SRC-F725E90B2A-L000137](../../tests/test_web_agent.py#L137) | 137 | `""` | — |
| [SRC-F725E90B2A-L000138](../../tests/test_web_agent.py#L138) | 138 | `"def test_agent_returns_search_snippets_if_model_not_configured(monkeypatch):"` | — |
| [SRC-F725E90B2A-L000139](../../tests/test_web_agent.py#L139) | 139 | `"    agent = WebAgent()"` | — |
| [SRC-F725E90B2A-L000140](../../tests/test_web_agent.py#L140) | 140 | `"    agent.api_key = \"\""` | — |
| [SRC-F725E90B2A-L000141](../../tests/test_web_agent.py#L141) | 141 | `"    monkeypatch.setattr("` | — |
| [SRC-F725E90B2A-L000142](../../tests/test_web_agent.py#L142) | 142 | `"        agent,"` | — |
| [SRC-F725E90B2A-L000143](../../tests/test_web_agent.py#L143) | 143 | `"        \"_collect_research\","` | — |
| [SRC-F725E90B2A-L000144](../../tests/test_web_agent.py#L144) | 144 | `"        lambda plan: ("` | — |
| [SRC-F725E90B2A-L000145](../../tests/test_web_agent.py#L145) | 145 | `"            [sample_source(0), sample_source(1)],"` | — |
| [SRC-F725E90B2A-L000146](../../tests/test_web_agent.py#L146) | 146 | `"            [],"` | — |
