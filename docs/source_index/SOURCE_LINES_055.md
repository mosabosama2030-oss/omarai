# Omarai Source Lines

<!-- ملف مولّد آليًا بواسطة docs/generate_index.py؛ لا تعدّله يدويًا. -->

- الصفحة: **055**
- سجلات الأسطر: **800**
- النطاق: SRC-4405E7912C-L000331 إلى SRC-3D0DE98F65-L000062
- الفهرس الرئيسي: [SOURCE LINES INDEX](../SOURCE_LINES_INDEX.md)

## اختبارات

### FILE-4405E7912C — [tests/test_multitenant_api.py](../../tests/test_multitenant_api.py#L1)

- النوع: **Python**
- نطاق الفهرسة: جرد الملف + AST Python

| كود السطر | السطر | النص الكامل للسطر | كود الوسم |
|---|---:|---|---|
| [SRC-4405E7912C-L000331](../../tests/test_multitenant_api.py#L331) | 331 | `"    tenant_api, monkeypatch"` | — |
| [SRC-4405E7912C-L000332](../../tests/test_multitenant_api.py#L332) | 332 | `"):"` | — |
| [SRC-4405E7912C-L000333](../../tests/test_multitenant_api.py#L333) | 333 | `"    from api.omarai import WebAgent"` | — |
| [SRC-4405E7912C-L000334](../../tests/test_multitenant_api.py#L334) | 334 | `""` | — |
| [SRC-4405E7912C-L000335](../../tests/test_multitenant_api.py#L335) | 335 | `"    base, store = tenant_api"` | — |
| [SRC-4405E7912C-L000336](../../tests/test_multitenant_api.py#L336) | 336 | `"    tenant_id = store.create_tenant(\"Smoke Profile Owner\", \"smoke-profile-owner\")"` | — |
| [SRC-4405E7912C-L000337](../../tests/test_multitenant_api.py#L337) | 337 | `"    user_id = store.create_user(\"smoke-profile@example.test\", \"Smoke Profile Owner\")"` | — |
| [SRC-4405E7912C-L000338](../../tests/test_multitenant_api.py#L338) | 338 | `"    store.add_membership(tenant_id, user_id, \"sales_agent\")"` | — |
| [SRC-4405E7912C-L000339](../../tests/test_multitenant_api.py#L339) | 339 | `"    token = \"smoke-profile-token-\" + \"P\" * 32"` | — |
| [SRC-4405E7912C-L000340](../../tests/test_multitenant_api.py#L340) | 340 | `"    store.create_api_token(token, tenant_id, user_id)"` | — |
| [SRC-4405E7912C-L000341](../../tests/test_multitenant_api.py#L341) | 341 | `"    observed = {}"` | — |
| [SRC-4405E7912C-L000342](../../tests/test_multitenant_api.py#L342) | 342 | `""` | — |
| [SRC-4405E7912C-L000343](../../tests/test_multitenant_api.py#L343) | 343 | `"    def fake_answer(self, question, history=None, mode=\"auto\", *, budget_profile=\"default\"):"` | — |
| [SRC-4405E7912C-L000344](../../tests/test_multitenant_api.py#L344) | 344 | `"        observed.update({"` | — |
| [SRC-4405E7912C-L000345](../../tests/test_multitenant_api.py#L345) | 345 | `"            \"question\": question,"` | — |
| [SRC-4405E7912C-L000346](../../tests/test_multitenant_api.py#L346) | 346 | `"            \"history\": history,"` | — |
| [SRC-4405E7912C-L000347](../../tests/test_multitenant_api.py#L347) | 347 | `"            \"mode\": mode,"` | — |
| [SRC-4405E7912C-L000348](../../tests/test_multitenant_api.py#L348) | 348 | `"            \"budget_profile\": budget_profile,"` | — |
| [SRC-4405E7912C-L000349](../../tests/test_multitenant_api.py#L349) | 349 | `"        })"` | — |
| [SRC-4405E7912C-L000350](../../tests/test_multitenant_api.py#L350) | 350 | `"        return {\"answer\": \"test answer\"}"` | — |
| [SRC-4405E7912C-L000351](../../tests/test_multitenant_api.py#L351) | 351 | `""` | — |
| [SRC-4405E7912C-L000352](../../tests/test_multitenant_api.py#L352) | 352 | `"    monkeypatch.setattr(WebAgent, \"answer\", fake_answer)"` | — |
| [SRC-4405E7912C-L000353](../../tests/test_multitenant_api.py#L353) | 353 | `"    status, result = request_json("` | — |
| [SRC-4405E7912C-L000354](../../tests/test_multitenant_api.py#L354) | 354 | `"        base,"` | — |
| [SRC-4405E7912C-L000355](../../tests/test_multitenant_api.py#L355) | 355 | `"        \"/api/agent\","` | — |
| [SRC-4405E7912C-L000356](../../tests/test_multitenant_api.py#L356) | 356 | `"        method=\"POST\","` | — |
| [SRC-4405E7912C-L000357](../../tests/test_multitenant_api.py#L357) | 357 | `"        token=token,"` | — |
| [SRC-4405E7912C-L000358](../../tests/test_multitenant_api.py#L358) | 358 | `"        payload={"` | — |
| [SRC-4405E7912C-L000359](../../tests/test_multitenant_api.py#L359) | 359 | `"            \"question\": \"اختبار ميزانية القبول\","` | — |
| [SRC-4405E7912C-L000360](../../tests/test_multitenant_api.py#L360) | 360 | `"            \"mode\": \"auto\","` | — |
| [SRC-4405E7912C-L000361](../../tests/test_multitenant_api.py#L361) | 361 | `"            \"request_profile\": \"hosted_smoke\","` | — |
| [SRC-4405E7912C-L000362](../../tests/test_multitenant_api.py#L362) | 362 | `"        },"` | — |
| [SRC-4405E7912C-L000363](../../tests/test_multitenant_api.py#L363) | 363 | `"    )"` | — |
| [SRC-4405E7912C-L000364](../../tests/test_multitenant_api.py#L364) | 364 | `"    assert status == 200"` | — |
| [SRC-4405E7912C-L000365](../../tests/test_multitenant_api.py#L365) | 365 | `"    assert result[\"answer\"] == \"test answer\""` | — |
| [SRC-4405E7912C-L000366](../../tests/test_multitenant_api.py#L366) | 366 | `"    assert observed == {"` | — |
| [SRC-4405E7912C-L000367](../../tests/test_multitenant_api.py#L367) | 367 | `"        \"question\": \"اختبار ميزانية القبول\","` | — |
| [SRC-4405E7912C-L000368](../../tests/test_multitenant_api.py#L368) | 368 | `"        \"history\": [],"` | — |
| [SRC-4405E7912C-L000369](../../tests/test_multitenant_api.py#L369) | 369 | `"        \"mode\": \"auto\","` | — |
| [SRC-4405E7912C-L000370](../../tests/test_multitenant_api.py#L370) | 370 | `"        \"budget_profile\": \"hosted_smoke\","` | — |
| [SRC-4405E7912C-L000371](../../tests/test_multitenant_api.py#L371) | 371 | `"    }"` | — |
| [SRC-4405E7912C-L000372](../../tests/test_multitenant_api.py#L372) | 372 | `""` | — |
| [SRC-4405E7912C-L000373](../../tests/test_multitenant_api.py#L373) | 373 | `"    status, error = request_json("` | — |
| [SRC-4405E7912C-L000374](../../tests/test_multitenant_api.py#L374) | 374 | `"        base,"` | — |
| [SRC-4405E7912C-L000375](../../tests/test_multitenant_api.py#L375) | 375 | `"        \"/api/agent\","` | — |
| [SRC-4405E7912C-L000376](../../tests/test_multitenant_api.py#L376) | 376 | `"        method=\"POST\","` | — |
| [SRC-4405E7912C-L000377](../../tests/test_multitenant_api.py#L377) | 377 | `"        token=token,"` | — |
| [SRC-4405E7912C-L000378](../../tests/test_multitenant_api.py#L378) | 378 | `"        payload={\"question\": \"اختبار ملف غير مسموح\", \"request_profile\": \"unbounded\"},"` | — |
| [SRC-4405E7912C-L000379](../../tests/test_multitenant_api.py#L379) | 379 | `"    )"` | — |
| [SRC-4405E7912C-L000380](../../tests/test_multitenant_api.py#L380) | 380 | `"    assert status == 400"` | — |
| [SRC-4405E7912C-L000381](../../tests/test_multitenant_api.py#L381) | 381 | `"    assert \"request_profile\" in error[\"error\"]"` | — |
| [SRC-4405E7912C-L000382](../../tests/test_multitenant_api.py#L382) | 382 | `"    assert observed[\"budget_profile\"] == \"hosted_smoke\""` | — |
| [SRC-4405E7912C-L000383](../../tests/test_multitenant_api.py#L383) | 383 | `""` | — |
| [SRC-4405E7912C-L000384](../../tests/test_multitenant_api.py#L384) | 384 | `"    status, result = request_json("` | — |
| [SRC-4405E7912C-L000385](../../tests/test_multitenant_api.py#L385) | 385 | `"        base,"` | — |
| [SRC-4405E7912C-L000386](../../tests/test_multitenant_api.py#L386) | 386 | `"        \"/api/agent\","` | — |
| [SRC-4405E7912C-L000387](../../tests/test_multitenant_api.py#L387) | 387 | `"        method=\"POST\","` | — |
| [SRC-4405E7912C-L000388](../../tests/test_multitenant_api.py#L388) | 388 | `"        token=token,"` | — |
| [SRC-4405E7912C-L000389](../../tests/test_multitenant_api.py#L389) | 389 | `"        payload={\"question\": \"اختبار التوافق مع الملف الافتراضي\"},"` | — |
| [SRC-4405E7912C-L000390](../../tests/test_multitenant_api.py#L390) | 390 | `"    )"` | — |
| [SRC-4405E7912C-L000391](../../tests/test_multitenant_api.py#L391) | 391 | `"    assert status == 200"` | — |
| [SRC-4405E7912C-L000392](../../tests/test_multitenant_api.py#L392) | 392 | `"    assert result[\"answer\"] == \"test answer\""` | — |
| [SRC-4405E7912C-L000393](../../tests/test_multitenant_api.py#L393) | 393 | `"    assert observed[\"budget_profile\"] == \"default\""` | — |
## اختبارات

### FILE-44CDA52D01 — [tests/test_omarai.py](../../tests/test_omarai.py#L1)

- النوع: **Python**
- نطاق الفهرسة: جرد الملف + AST Python

| كود السطر | السطر | النص الكامل للسطر | كود الوسم |
|---|---:|---|---|
| [SRC-44CDA52D01-L000001](../../tests/test_omarai.py#L1) | 1 | `"import csv"` | — |
| [SRC-44CDA52D01-L000002](../../tests/test_omarai.py#L2) | 2 | `""` | — |
| [SRC-44CDA52D01-L000003](../../tests/test_omarai.py#L3) | 3 | `"import pytest"` | — |
| [SRC-44CDA52D01-L000004](../../tests/test_omarai.py#L4) | 4 | `""` | — |
| [SRC-44CDA52D01-L000005](../../tests/test_omarai.py#L5) | 5 | `"from agents.omarai import LeadStore, analyze, normalize"` | — |
| [SRC-44CDA52D01-L000006](../../tests/test_omarai.py#L6) | 6 | `""` | — |
| [SRC-44CDA52D01-L000007](../../tests/test_omarai.py#L7) | 7 | `""` | — |
| [SRC-44CDA52D01-L000008](../../tests/test_omarai.py#L8) | 8 | `"def test_arabic_normalization():"` | — |
| [SRC-44CDA52D01-L000009](../../tests/test_omarai.py#L9) | 9 | `"    assert normalize(\"إيجارٌ ـ شقة\") == normalize(\"ايجار شقة\")"` | — |
| [SRC-44CDA52D01-L000010](../../tests/test_omarai.py#L10) | 10 | `""` | — |
| [SRC-44CDA52D01-L000011](../../tests/test_omarai.py#L11) | 11 | `"def test_high_intent_with_next_step():"` | — |
| [SRC-44CDA52D01-L000012](../../tests/test_omarai.py#L12) | 12 | `"    result=analyze(\"بدور على شقة وممكن معاينة\")"` | — |
| [SRC-44CDA52D01-L000013](../../tests/test_omarai.py#L13) | 13 | `"    assert result[\"label\"]==\"high_intent\""` | — |
| [SRC-44CDA52D01-L000014](../../tests/test_omarai.py#L14) | 14 | `"    assert result[\"score\"]>=55"` | — |
| [SRC-44CDA52D01-L000015](../../tests/test_omarai.py#L15) | 15 | `""` | — |
| [SRC-44CDA52D01-L000016](../../tests/test_omarai.py#L16) | 16 | `"def test_non_buyer_override():"` | — |
| [SRC-44CDA52D01-L000017](../../tests/test_omarai.py#L17) | 17 | `"    result=analyze(\"مش عايز اشتري، عايز ابيع شقة\")"` | — |
| [SRC-44CDA52D01-L000018](../../tests/test_omarai.py#L18) | 18 | `"    assert result[\"label\"]==\"not_buyer_signal\""` | — |
| [SRC-44CDA52D01-L000019](../../tests/test_omarai.py#L19) | 19 | `"    assert result[\"score\"]==0"` | — |
| [SRC-44CDA52D01-L000020](../../tests/test_omarai.py#L20) | 20 | `""` | — |
| [SRC-44CDA52D01-L000021](../../tests/test_omarai.py#L21) | 21 | `"def test_empty_text_rejected():"` | — |
| [SRC-44CDA52D01-L000022](../../tests/test_omarai.py#L22) | 22 | `"    with pytest.raises(ValueError):"` | — |
| [SRC-44CDA52D01-L000023](../../tests/test_omarai.py#L23) | 23 | `"        analyze(\" \")"` | — |
| [SRC-44CDA52D01-L000024](../../tests/test_omarai.py#L24) | 24 | `""` | — |
| [SRC-44CDA52D01-L000025](../../tests/test_omarai.py#L25) | 25 | `"def test_url_required_and_validated(tmp_path):"` | — |
| [SRC-44CDA52D01-L000026](../../tests/test_omarai.py#L26) | 26 | `"    store=LeadStore(tmp_path/\"db.sqlite3\")"` | — |
| [SRC-44CDA52D01-L000027](../../tests/test_omarai.py#L27) | 27 | `"    with pytest.raises(ValueError):"` | — |
| [SRC-44CDA52D01-L000028](../../tests/test_omarai.py#L28) | 28 | `"        store.add(\"بدور على شقة\",\"\",\"manual\")"` | — |
| [SRC-44CDA52D01-L000029](../../tests/test_omarai.py#L29) | 29 | `"    with pytest.raises(ValueError):"` | — |
| [SRC-44CDA52D01-L000030](../../tests/test_omarai.py#L30) | 30 | `"        store.add(\"بدور على شقة\",\"file:///tmp/private\",\"manual\")"` | — |
| [SRC-44CDA52D01-L000031](../../tests/test_omarai.py#L31) | 31 | `""` | — |
| [SRC-44CDA52D01-L000032](../../tests/test_omarai.py#L32) | 32 | `"def test_duplicate_is_idempotent(tmp_path):"` | — |
| [SRC-44CDA52D01-L000033](../../tests/test_omarai.py#L33) | 33 | `"    store=LeadStore(tmp_path/\"db.sqlite3\")"` | — |
| [SRC-44CDA52D01-L000034](../../tests/test_omarai.py#L34) | 34 | `"    one,created1=store.add(\"بدور على شقة\",\"https://example.com/post/1\",\"facebook\")"` | — |
| [SRC-44CDA52D01-L000035](../../tests/test_omarai.py#L35) | 35 | `"    two,created2=store.add(\"بدور على شقة\",\"https://example.com/post/1\",\"facebook\")"` | — |
| [SRC-44CDA52D01-L000036](../../tests/test_omarai.py#L36) | 36 | `"    assert created1 is True and created2 is False"` | — |
| [SRC-44CDA52D01-L000037](../../tests/test_omarai.py#L37) | 37 | `"    assert one[\"id\"]==two[\"id\"]"` | — |
| [SRC-44CDA52D01-L000038](../../tests/test_omarai.py#L38) | 38 | `"    assert len(store.list())==1"` | — |
| [SRC-44CDA52D01-L000039](../../tests/test_omarai.py#L39) | 39 | `""` | — |
| [SRC-44CDA52D01-L000040](../../tests/test_omarai.py#L40) | 40 | `"def test_status_updates_are_explicit(tmp_path):"` | — |
| [SRC-44CDA52D01-L000041](../../tests/test_omarai.py#L41) | 41 | `"    store=LeadStore(tmp_path/\"db.sqlite3\")"` | — |
| [SRC-44CDA52D01-L000042](../../tests/test_omarai.py#L42) | 42 | `"    lead,_=store.add(\"بدور على شقة\",\"https://example.com/p\",\"manual\")"` | — |
| [SRC-44CDA52D01-L000043](../../tests/test_omarai.py#L43) | 43 | `"    updated=store.update_status(lead[\"id\"],\"qualified\")"` | — |
| [SRC-44CDA52D01-L000044](../../tests/test_omarai.py#L44) | 44 | `"    assert updated[\"status\"]==\"qualified\""` | — |
| [SRC-44CDA52D01-L000045](../../tests/test_omarai.py#L45) | 45 | `"    with pytest.raises(ValueError):"` | — |
| [SRC-44CDA52D01-L000046](../../tests/test_omarai.py#L46) | 46 | `"        store.update_status(lead[\"id\"],\"magic\")"` | — |
| [SRC-44CDA52D01-L000047](../../tests/test_omarai.py#L47) | 47 | `""` | — |
| [SRC-44CDA52D01-L000048](../../tests/test_omarai.py#L48) | 48 | `"def test_csv_requires_columns(tmp_path):"` | — |
| [SRC-44CDA52D01-L000049](../../tests/test_omarai.py#L49) | 49 | `"    bad=tmp_path/\"bad.csv\""` | — |
| [SRC-44CDA52D01-L000050](../../tests/test_omarai.py#L50) | 50 | `"    bad.write_text(\"foo,bar\\na,b\\n\",encoding=\"utf-8\")"` | — |
| [SRC-44CDA52D01-L000051](../../tests/test_omarai.py#L51) | 51 | `"    store=LeadStore(tmp_path/\"db.sqlite3\")"` | — |
| [SRC-44CDA52D01-L000052](../../tests/test_omarai.py#L52) | 52 | `"    with pytest.raises(ValueError):"` | — |
| [SRC-44CDA52D01-L000053](../../tests/test_omarai.py#L53) | 53 | `"        store.import_csv(bad)"` | — |
| [SRC-44CDA52D01-L000054](../../tests/test_omarai.py#L54) | 54 | `""` | — |
| [SRC-44CDA52D01-L000055](../../tests/test_omarai.py#L55) | 55 | `"def test_csv_export_neutralizes_spreadsheet_formula_injection(tmp_path):"` | — |
| [SRC-44CDA52D01-L000056](../../tests/test_omarai.py#L56) | 56 | `"    store = LeadStore(tmp_path / \"db.sqlite3\")"` | — |
| [SRC-44CDA52D01-L000057](../../tests/test_omarai.py#L57) | 57 | `"    store.add("` | — |
| [SRC-44CDA52D01-L000058](../../tests/test_omarai.py#L58) | 58 | `"        '=HYPERLINK(\"https://evil.example\",\"click\")',"` | — |
| [SRC-44CDA52D01-L000059](../../tests/test_omarai.py#L59) | 59 | `"        \"https://example.com/post/1\","` | — |
| [SRC-44CDA52D01-L000060](../../tests/test_omarai.py#L60) | 60 | `"        platform=\"manual\","` | — |
| [SRC-44CDA52D01-L000061](../../tests/test_omarai.py#L61) | 61 | `"        note=\"  +SUM(1,1)\","` | — |
| [SRC-44CDA52D01-L000062](../../tests/test_omarai.py#L62) | 62 | `"    )"` | — |
| [SRC-44CDA52D01-L000063](../../tests/test_omarai.py#L63) | 63 | `"    store.add("` | — |
| [SRC-44CDA52D01-L000064](../../tests/test_omarai.py#L64) | 64 | `"        \"\\u00a0\\ufeff=1+1\","` | — |
| [SRC-44CDA52D01-L000065](../../tests/test_omarai.py#L65) | 65 | `"        \"https://example.com/post/2\","` | — |
| [SRC-44CDA52D01-L000066](../../tests/test_omarai.py#L66) | 66 | `"        platform=\"manual\","` | — |
| [SRC-44CDA52D01-L000067](../../tests/test_omarai.py#L67) | 67 | `"        note=\"\\u00a0\\ufeff=SUM(1,1)\","` | — |
| [SRC-44CDA52D01-L000068](../../tests/test_omarai.py#L68) | 68 | `"    )"` | — |
| [SRC-44CDA52D01-L000069](../../tests/test_omarai.py#L69) | 69 | `"    destination = tmp_path / \"export.csv\""` | — |
| [SRC-44CDA52D01-L000070](../../tests/test_omarai.py#L70) | 70 | `"    assert store.export_csv(destination) == 2"` | — |
| [SRC-44CDA52D01-L000071](../../tests/test_omarai.py#L71) | 71 | `"    raw_csv = destination.read_text(encoding=\"utf-8-sig\")"` | — |
| [SRC-44CDA52D01-L000072](../../tests/test_omarai.py#L72) | 72 | `"    assert '\"\\t=HYPERLINK(' in raw_csv"` | — |
| [SRC-44CDA52D01-L000073](../../tests/test_omarai.py#L73) | 73 | `"    assert '\"\\t  +SUM' in raw_csv"` | — |
| [SRC-44CDA52D01-L000074](../../tests/test_omarai.py#L74) | 74 | `""` | — |
| [SRC-44CDA52D01-L000075](../../tests/test_omarai.py#L75) | 75 | `"    with destination.open(newline=\"\", encoding=\"utf-8-sig\") as stream:"` | — |
| [SRC-44CDA52D01-L000076](../../tests/test_omarai.py#L76) | 76 | `"        rows = list(csv.DictReader(stream))"` | — |
| [SRC-44CDA52D01-L000077](../../tests/test_omarai.py#L77) | 77 | `""` | — |
| [SRC-44CDA52D01-L000078](../../tests/test_omarai.py#L78) | 78 | `"    row1 = next(row for row in rows if row[\"source_url\"] == \"https://example.com/post/1\")"` | — |
| [SRC-44CDA52D01-L000079](../../tests/test_omarai.py#L79) | 79 | `"    row2 = next(row for row in rows if row[\"source_url\"] == \"https://example.com/post/2\")"` | — |
| [SRC-44CDA52D01-L000080](../../tests/test_omarai.py#L80) | 80 | `"    assert row1[\"text\"].startswith(\"\\t=\")"` | — |
| [SRC-44CDA52D01-L000081](../../tests/test_omarai.py#L81) | 81 | `"    assert row1[\"note\"].startswith(\"\\t  +\")"` | — |
| [SRC-44CDA52D01-L000082](../../tests/test_omarai.py#L82) | 82 | `"    assert row2[\"text\"].startswith(\"\\t\\ufeff=\")"` | — |
| [SRC-44CDA52D01-L000083](../../tests/test_omarai.py#L83) | 83 | `"    assert row2[\"note\"].startswith(\"\\t\\u00a0\\ufeff=\")"` | — |
| [SRC-44CDA52D01-L000084](../../tests/test_omarai.py#L84) | 84 | `""` | — |
| [SRC-44CDA52D01-L000085](../../tests/test_omarai.py#L85) | 85 | `""` | — |
| [SRC-44CDA52D01-L000086](../../tests/test_omarai.py#L86) | 86 | `""` | — |
| [SRC-44CDA52D01-L000087](../../tests/test_omarai.py#L87) | 87 | `"def test_generic_fire_alarm_and_supplier_requests_are_sector_neutral():"` | — |
| [SRC-44CDA52D01-L000088](../../tests/test_omarai.py#L88) | 88 | `"    fire_alarm = analyze(\"نحتاج نظام إنذار حريق للمصنع\")"` | — |
| [SRC-44CDA52D01-L000089](../../tests/test_omarai.py#L89) | 89 | `"    supplier = analyze(\"نبحث عن مورد لافتات لمشروع جديد\")"` | — |
| [SRC-44CDA52D01-L000090](../../tests/test_omarai.py#L90) | 90 | `"    assert fire_alarm[\"label\"] == \"high_intent\""` | — |
| [SRC-44CDA52D01-L000091](../../tests/test_omarai.py#L91) | 91 | `"    assert supplier[\"label\"] == \"high_intent\""` | — |
| [SRC-44CDA52D01-L000092](../../tests/test_omarai.py#L92) | 92 | `"    assert fire_alarm[\"score\"] >= 55"` | — |
| [SRC-44CDA52D01-L000093](../../tests/test_omarai.py#L93) | 93 | `"    assert supplier[\"score\"] >= 55"` | — |
| [SRC-44CDA52D01-L000094](../../tests/test_omarai.py#L94) | 94 | `""` | — |
| [SRC-44CDA52D01-L000095](../../tests/test_omarai.py#L95) | 95 | `""` | — |
| [SRC-44CDA52D01-L000096](../../tests/test_omarai.py#L96) | 96 | `"def test_product_mention_alone_does_not_create_a_demand_signal():"` | — |
| [SRC-44CDA52D01-L000097](../../tests/test_omarai.py#L97) | 97 | `"    result = analyze(\"نظام إنذار حريق\")"` | — |
| [SRC-44CDA52D01-L000098](../../tests/test_omarai.py#L98) | 98 | `"    assert result[\"label\"] == \"unclear\""` | — |
| [SRC-44CDA52D01-L000099](../../tests/test_omarai.py#L99) | 99 | `"    assert result[\"score\"] == 0"` | — |
| [SRC-44CDA52D01-L000100](../../tests/test_omarai.py#L100) | 100 | `""` | — |
| [SRC-44CDA52D01-L000101](../../tests/test_omarai.py#L101) | 101 | `""` | — |
| [SRC-44CDA52D01-L000102](../../tests/test_omarai.py#L102) | 102 | `"@pytest.mark.parametrize("` | — |
| [SRC-44CDA52D01-L000103](../../tests/test_omarai.py#L103) | 103 | `"    \"text\","` | — |
| [SRC-44CDA52D01-L000104](../../tests/test_omarai.py#L104) | 104 | `"    ["` | — |
| [SRC-44CDA52D01-L000105](../../tests/test_omarai.py#L105) | 105 | `"        \"مش بدور على شقة\","` | — |
| [SRC-44CDA52D01-L000106](../../tests/test_omarai.py#L106) | 106 | `"        \"مش محتاج نظام إنذار حريق\","` | — |
| [SRC-44CDA52D01-L000107](../../tests/test_omarai.py#L107) | 107 | `"        \"لا نحتاج مورد لافتات\","` | — |
| [SRC-44CDA52D01-L000108](../../tests/test_omarai.py#L108) | 108 | `"        \"not looking for a supplier\","` | — |
| [SRC-44CDA52D01-L000109](../../tests/test_omarai.py#L109) | 109 | `"        \"we do not need a fire alarm system\","` | — |
| [SRC-44CDA52D01-L000110](../../tests/test_omarai.py#L110) | 110 | `"    ],"` | — |
| [SRC-44CDA52D01-L000111](../../tests/test_omarai.py#L111) | 111 | `")"` | — |
| [SRC-44CDA52D01-L000112](../../tests/test_omarai.py#L112) | 112 | `"def test_explicit_negation_never_scores_as_buyer_intent(text):"` | — |
| [SRC-44CDA52D01-L000113](../../tests/test_omarai.py#L113) | 113 | `"    result = analyze(text)"` | — |
| [SRC-44CDA52D01-L000114](../../tests/test_omarai.py#L114) | 114 | `"    assert result[\"label\"] == \"not_buyer_signal\""` | — |
| [SRC-44CDA52D01-L000115](../../tests/test_omarai.py#L115) | 115 | `"    assert result[\"score\"] == 0"` | — |
| [SRC-44CDA52D01-L000116](../../tests/test_omarai.py#L116) | 116 | `""` | — |
| [SRC-44CDA52D01-L000117](../../tests/test_omarai.py#L117) | 117 | `""` | — |
| [SRC-44CDA52D01-L000118](../../tests/test_omarai.py#L118) | 118 | `"@pytest.mark.parametrize("` | — |
| [SRC-44CDA52D01-L000119](../../tests/test_omarai.py#L119) | 119 | `"    \"text\","` | — |
| [SRC-44CDA52D01-L000120](../../tests/test_omarai.py#L120) | 120 | `"    ["` | — |
| [SRC-44CDA52D01-L000121](../../tests/test_omarai.py#L121) | 121 | `"        \"تم الشراء بالفعل\","` | — |
| [SRC-44CDA52D01-L000122](../../tests/test_omarai.py#L122) | 122 | `"        \"وجدنا مورد وتم التعاقد\","` | — |
| [SRC-44CDA52D01-L000123](../../tests/test_omarai.py#L123) | 123 | `"        \"already purchased the equipment\","` | — |
| [SRC-44CDA52D01-L000124](../../tests/test_omarai.py#L124) | 124 | `"        \"supplier selected\","` | — |
| [SRC-44CDA52D01-L000125](../../tests/test_omarai.py#L125) | 125 | `"        \"كنت بدور على شقة\","` | — |
| [SRC-44CDA52D01-L000126](../../tests/test_omarai.py#L126) | 126 | `"    ],"` | — |
| [SRC-44CDA52D01-L000127](../../tests/test_omarai.py#L127) | 127 | `")"` | — |
| [SRC-44CDA52D01-L000128](../../tests/test_omarai.py#L128) | 128 | `"def test_completed_or_past_need_is_not_active_demand(text):"` | — |
| [SRC-44CDA52D01-L000129](../../tests/test_omarai.py#L129) | 129 | `"    result = analyze(text)"` | — |
| [SRC-44CDA52D01-L000130](../../tests/test_omarai.py#L130) | 130 | `"    assert result[\"label\"] == \"closed_or_stale_signal\""` | — |
| [SRC-44CDA52D01-L000131](../../tests/test_omarai.py#L131) | 131 | `"    assert result[\"score\"] == 0"` | — |
| [SRC-44CDA52D01-L000132](../../tests/test_omarai.py#L132) | 132 | `""` | — |
| [SRC-44CDA52D01-L000133](../../tests/test_omarai.py#L133) | 133 | `""` | — |
| [SRC-44CDA52D01-L000134](../../tests/test_omarai.py#L134) | 134 | `"def test_product_and_location_context_do_not_inflate_demand_score():"` | — |
| [SRC-44CDA52D01-L000135](../../tests/test_omarai.py#L135) | 135 | `"    result = analyze("` | — |
| [SRC-44CDA52D01-L000136](../../tests/test_omarai.py#L136) | 136 | `"        \"نظام إنذار حريق في القاهرة\","` | — |
| [SRC-44CDA52D01-L000137](../../tests/test_omarai.py#L137) | 137 | `"        product_terms=[\"نظام إنذار حريق\"],"` | — |
| [SRC-44CDA52D01-L000138](../../tests/test_omarai.py#L138) | 138 | `"        location_terms=[\"القاهرة\"],"` | — |
| [SRC-44CDA52D01-L000139](../../tests/test_omarai.py#L139) | 139 | `"    )"` | — |
| [SRC-44CDA52D01-L000140](../../tests/test_omarai.py#L140) | 140 | `"    assert result[\"score\"] == 0"` | — |
| [SRC-44CDA52D01-L000141](../../tests/test_omarai.py#L141) | 141 | `"    assert result[\"label\"] == \"unclear\""` | — |
| [SRC-44CDA52D01-L000142](../../tests/test_omarai.py#L142) | 142 | `"    assert {item[\"category\"] for item in result[\"matched_signals\"]} == {"` | — |
| [SRC-44CDA52D01-L000143](../../tests/test_omarai.py#L143) | 143 | `"        \"product_context\","` | — |
| [SRC-44CDA52D01-L000144](../../tests/test_omarai.py#L144) | 144 | `"        \"location_context\","` | — |
| [SRC-44CDA52D01-L000145](../../tests/test_omarai.py#L145) | 145 | `"    }"` | — |
| [SRC-44CDA52D01-L000146](../../tests/test_omarai.py#L146) | 146 | `""` | — |
| [SRC-44CDA52D01-L000147](../../tests/test_omarai.py#L147) | 147 | `""` | — |
| [SRC-44CDA52D01-L000148](../../tests/test_omarai.py#L148) | 148 | `""` | — |
| [SRC-44CDA52D01-L000149](../../tests/test_omarai.py#L149) | 149 | `"def test_lead_store_uses_domain_signal_and_qualification_contracts(tmp_path):"` | — |
| [SRC-44CDA52D01-L000150](../../tests/test_omarai.py#L150) | 150 | `"    store = LeadStore(tmp_path / \"domain-contracts.sqlite3\")"` | — |
| [SRC-44CDA52D01-L000151](../../tests/test_omarai.py#L151) | 151 | `"    lead, created = store.add("` | — |
| [SRC-44CDA52D01-L000152](../../tests/test_omarai.py#L152) | 152 | `"        \"نحتاج نظام إنذار حريق للمصنع\","` | — |
| [SRC-44CDA52D01-L000153](../../tests/test_omarai.py#L153) | 153 | `"        \"https://example.com/demand/1\","` | — |
| [SRC-44CDA52D01-L000154](../../tests/test_omarai.py#L154) | 154 | `"        platform=\"manual\","` | — |
| [SRC-44CDA52D01-L000155](../../tests/test_omarai.py#L155) | 155 | `"    )"` | — |
| [SRC-44CDA52D01-L000156](../../tests/test_omarai.py#L156) | 156 | `"    assert created is True"` | — |
| [SRC-44CDA52D01-L000157](../../tests/test_omarai.py#L157) | 157 | `"    assessment = lead[\"assessment\"]"` | — |
| [SRC-44CDA52D01-L000158](../../tests/test_omarai.py#L158) | 158 | `"    assert assessment[\"signal_type\"] == \"direct_purchase_request\""` | — |
| [SRC-44CDA52D01-L000159](../../tests/test_omarai.py#L159) | 159 | `"    assert assessment[\"domain_signal\"][\"signal_type\"] == \"direct_purchase_request\""` | — |
| [SRC-44CDA52D01-L000160](../../tests/test_omarai.py#L160) | 160 | `"    assert assessment[\"domain_signal\"][\"evidence\"][\"content_basis\"] == \"user_provided\""` | — |
| [SRC-44CDA52D01-L000161](../../tests/test_omarai.py#L161) | 161 | `"    assert assessment[\"domain_signal\"][\"product_fit\"] == \"unassessed\""` | — |
| [SRC-44CDA52D01-L000162](../../tests/test_omarai.py#L162) | 162 | `"    assert assessment[\"qualification\"][\"identity_status\"] == \"unknown\""` | — |
| [SRC-44CDA52D01-L000163](../../tests/test_omarai.py#L163) | 163 | `"    assert \"freshness\" in assessment[\"qualification\"][\"missing_information\"]"` | — |
| [SRC-44CDA52D01-L000164](../../tests/test_omarai.py#L164) | 164 | `""` | — |
| [SRC-44CDA52D01-L000165](../../tests/test_omarai.py#L165) | 165 | `""` | — |
| [SRC-44CDA52D01-L000166](../../tests/test_omarai.py#L166) | 166 | `"def test_explicit_demand_types_are_not_product_fit_or_purchase_probability():"` | — |
| [SRC-44CDA52D01-L000167](../../tests/test_omarai.py#L167) | 167 | `"    direct = analyze(\"نبحث عن مورد لافتات للمشروع\")"` | — |
| [SRC-44CDA52D01-L000168](../../tests/test_omarai.py#L168) | 168 | `"    quote = analyze(\"نحتاج عرض سعر لنظام إنذار حريق\")"` | — |
| [SRC-44CDA52D01-L000169](../../tests/test_omarai.py#L169) | 169 | `"    product_only = analyze(\"نظام إنذار حريق\")"` | — |
| [SRC-44CDA52D01-L000170](../../tests/test_omarai.py#L170) | 170 | `"    assert direct[\"signal_type\"] == \"direct_purchase_request\""` | — |
| [SRC-44CDA52D01-L000171](../../tests/test_omarai.py#L171) | 171 | `"    assert quote[\"signal_type\"] == \"request_for_quotation\""` | — |
| [SRC-44CDA52D01-L000172](../../tests/test_omarai.py#L172) | 172 | `"    assert product_only[\"signal_type\"] == \"unknown\""` | — |
| [SRC-44CDA52D01-L000173](../../tests/test_omarai.py#L173) | 173 | `""` | — |
| [SRC-44CDA52D01-L000174](../../tests/test_omarai.py#L174) | 174 | `""` | — |
| [SRC-44CDA52D01-L000175](../../tests/test_omarai.py#L175) | 175 | `"@pytest.mark.parametrize("` | — |
| [SRC-44CDA52D01-L000176](../../tests/test_omarai.py#L176) | 176 | `"    \"text\","` | — |
| [SRC-44CDA52D01-L000177](../../tests/test_omarai.py#L177) | 177 | `"    ["` | — |
| [SRC-44CDA52D01-L000178](../../tests/test_omarai.py#L178) | 178 | `"        \"مطلوب نظام انذار حريق لمبنى اداري\","` | — |
| [SRC-44CDA52D01-L000179](../../tests/test_omarai.py#L179) | 179 | `"        \"ابحث عن مورد لافتات إعلانية\","` | — |
| [SRC-44CDA52D01-L000180](../../tests/test_omarai.py#L180) | 180 | `"        \"نحتاج صيانة لنظام الانذار\","` | — |
| [SRC-44CDA52D01-L000181](../../tests/test_omarai.py#L181) | 181 | `"        \"نرغب في شراء طفايات حريق\","` | — |
| [SRC-44CDA52D01-L000182](../../tests/test_omarai.py#L182) | 182 | `"    ],"` | — |
| [SRC-44CDA52D01-L000183](../../tests/test_omarai.py#L183) | 183 | `")"` | — |
| [SRC-44CDA52D01-L000184](../../tests/test_omarai.py#L184) | 184 | `"def test_non_property_procurement_requests_are_direct_demand(text):"` | — |
| [SRC-44CDA52D01-L000185](../../tests/test_omarai.py#L185) | 185 | `"    result = analyze(text)"` | — |
| [SRC-44CDA52D01-L000186](../../tests/test_omarai.py#L186) | 186 | `"    assert result[\"label\"] == \"high_intent\""` | — |
| [SRC-44CDA52D01-L000187](../../tests/test_omarai.py#L187) | 187 | `"    assert result[\"signal_type\"] == \"direct_purchase_request\""` | — |
| [SRC-44CDA52D01-L000188](../../tests/test_omarai.py#L188) | 188 | `""` | — |
| [SRC-44CDA52D01-L000189](../../tests/test_omarai.py#L189) | 189 | `""` | — |
| [SRC-44CDA52D01-L000190](../../tests/test_omarai.py#L190) | 190 | `"@pytest.mark.parametrize("` | — |
| [SRC-44CDA52D01-L000191](../../tests/test_omarai.py#L191) | 191 | `"    \"text\","` | — |
| [SRC-44CDA52D01-L000192](../../tests/test_omarai.py#L192) | 192 | `"    ["` | — |
| [SRC-44CDA52D01-L000193](../../tests/test_omarai.py#L193) | 193 | `"        \"نظام انذار حريق شركتنا تبيعه\","` | — |
| [SRC-44CDA52D01-L000194](../../tests/test_omarai.py#L194) | 194 | `"        \"مطلوب مهندس مبيعات\","` | — |
| [SRC-44CDA52D01-L000195](../../tests/test_omarai.py#L195) | 195 | `"        \"ما هي افضل انظمة الانذار\","` | — |
| [SRC-44CDA52D01-L000196](../../tests/test_omarai.py#L196) | 196 | `"    ],"` | — |
| [SRC-44CDA52D01-L000197](../../tests/test_omarai.py#L197) | 197 | `")"` | — |
| [SRC-44CDA52D01-L000198](../../tests/test_omarai.py#L198) | 198 | `"def test_product_mention_or_job_ad_is_not_a_buying_signal(text):"` | — |
| [SRC-44CDA52D01-L000199](../../tests/test_omarai.py#L199) | 199 | `"    result = analyze(text)"` | — |
| [SRC-44CDA52D01-L000200](../../tests/test_omarai.py#L200) | 200 | `"    assert result[\"score\"] == 0"` | — |
| [SRC-44CDA52D01-L000201](../../tests/test_omarai.py#L201) | 201 | `"    assert result[\"label\"] == \"unclear\""` | — |
| [SRC-44CDA52D01-L000202](../../tests/test_omarai.py#L202) | 202 | `""` | — |
| [SRC-44CDA52D01-L000203](../../tests/test_omarai.py#L203) | 203 | `""` | — |
| [SRC-44CDA52D01-L000204](../../tests/test_omarai.py#L204) | 204 | `"def test_procurement_phrase_with_negation_or_closure_is_not_live():"` | — |
| [SRC-44CDA52D01-L000205](../../tests/test_omarai.py#L205) | 205 | `"    assert analyze(\"مش محتاج نظام انذار\")[\"label\"] == \"not_buyer_signal\""` | — |
| [SRC-44CDA52D01-L000206](../../tests/test_omarai.py#L206) | 206 | `"    assert analyze(\"تم التعاقد على نظام انذار حريق\")[\"label\"] == \"closed_or_stale_signal\""` | — |
## اختبارات

### FILE-851E7A87D6 — [tests/test_postgres_store.py](../../tests/test_postgres_store.py#L1)

- النوع: **Python**
- نطاق الفهرسة: جرد الملف + AST Python

| كود السطر | السطر | النص الكامل للسطر | كود الوسم |
|---|---:|---|---|
| [SRC-851E7A87D6-L000001](../../tests/test_postgres_store.py#L1) | 1 | `"\"\"\"PostgreSQL integration tests for the Neon-backed LeadStore."` | — |
| [SRC-851E7A87D6-L000002](../../tests/test_postgres_store.py#L2) | 2 | `""` | — |
| [SRC-851E7A87D6-L000003](../../tests/test_postgres_store.py#L3) | 3 | `"These tests run only when OMARAI_TEST_DATABASE_URL points at an isolated test database."` | — |
| [SRC-851E7A87D6-L000004](../../tests/test_postgres_store.py#L4) | 4 | `"The CI workflow supplies an ephemeral PostgreSQL service; production credentials are never used."` | — |
| [SRC-851E7A87D6-L000005](../../tests/test_postgres_store.py#L5) | 5 | `"\"\"\""` | — |
| [SRC-851E7A87D6-L000006](../../tests/test_postgres_store.py#L6) | 6 | `"from __future__ import annotations"` | — |
| [SRC-851E7A87D6-L000007](../../tests/test_postgres_store.py#L7) | 7 | `""` | — |
| [SRC-851E7A87D6-L000008](../../tests/test_postgres_store.py#L8) | 8 | `"import os"` | — |
| [SRC-851E7A87D6-L000009](../../tests/test_postgres_store.py#L9) | 9 | `"import uuid"` | — |
| [SRC-851E7A87D6-L000010](../../tests/test_postgres_store.py#L10) | 10 | `""` | — |
| [SRC-851E7A87D6-L000011](../../tests/test_postgres_store.py#L11) | 11 | `"import pytest"` | — |
| [SRC-851E7A87D6-L000012](../../tests/test_postgres_store.py#L12) | 12 | `""` | — |
| [SRC-851E7A87D6-L000013](../../tests/test_postgres_store.py#L13) | 13 | `"from agents.omarai import LeadStore, _PostgresConnection, _qmark_to_psycopg"` | — |
| [SRC-851E7A87D6-L000014](../../tests/test_postgres_store.py#L14) | 14 | `""` | — |
| [SRC-851E7A87D6-L000015](../../tests/test_postgres_store.py#L15) | 15 | `""` | — |
| [SRC-851E7A87D6-L000016](../../tests/test_postgres_store.py#L16) | 16 | `"@pytest.fixture"` | — |
| [SRC-851E7A87D6-L000017](../../tests/test_postgres_store.py#L17) | 17 | `"def postgres_store():"` | — |
| [SRC-851E7A87D6-L000018](../../tests/test_postgres_store.py#L18) | 18 | `"    database_url = os.getenv(\"OMARAI_TEST_DATABASE_URL\", \"\").strip()"` | — |
| [SRC-851E7A87D6-L000019](../../tests/test_postgres_store.py#L19) | 19 | `"    if not database_url:"` | — |
| [SRC-851E7A87D6-L000020](../../tests/test_postgres_store.py#L20) | 20 | `"        pytest.skip(\"OMARAI_TEST_DATABASE_URL is not configured\")"` | — |
| [SRC-851E7A87D6-L000021](../../tests/test_postgres_store.py#L21) | 21 | `"    return LeadStore(database_url=database_url)"` | — |
| [SRC-851E7A87D6-L000022](../../tests/test_postgres_store.py#L22) | 22 | `""` | — |
| [SRC-851E7A87D6-L000023](../../tests/test_postgres_store.py#L23) | 23 | `""` | — |
| [SRC-851E7A87D6-L000024](../../tests/test_postgres_store.py#L24) | 24 | `"def _tenant_user(store: LeadStore, marker: str) -> tuple[str, str]:"` | — |
| [SRC-851E7A87D6-L000025](../../tests/test_postgres_store.py#L25) | 25 | `"    tenant_id = store.create_tenant(f\"PostgreSQL test {marker}\", f\"pg-{marker}\")"` | — |
| [SRC-851E7A87D6-L000026](../../tests/test_postgres_store.py#L26) | 26 | `"    user_id = store.create_user(f\"{marker}@example.invalid\", f\"PostgreSQL {marker}\")"` | — |
| [SRC-851E7A87D6-L000027](../../tests/test_postgres_store.py#L27) | 27 | `"    store.add_membership(tenant_id, user_id, \"owner\")"` | — |
| [SRC-851E7A87D6-L000028](../../tests/test_postgres_store.py#L28) | 28 | `"    return tenant_id, user_id"` | — |
| [SRC-851E7A87D6-L000029](../../tests/test_postgres_store.py#L29) | 29 | `""` | — |
| [SRC-851E7A87D6-L000030](../../tests/test_postgres_store.py#L30) | 30 | `""` | — |
| [SRC-851E7A87D6-L000031](../../tests/test_postgres_store.py#L31) | 31 | `"def test_postgres_leads_preserve_tenant_scoping_and_duplicate_semantics(postgres_store):"` | — |
| [SRC-851E7A87D6-L000032](../../tests/test_postgres_store.py#L32) | 32 | `"    marker = uuid.uuid4().hex"` | — |
| [SRC-851E7A87D6-L000033](../../tests/test_postgres_store.py#L33) | 33 | `"    tenant_a, _ = _tenant_user(postgres_store, f\"a-{marker}\")"` | — |
| [SRC-851E7A87D6-L000034](../../tests/test_postgres_store.py#L34) | 34 | `"    tenant_b, _ = _tenant_user(postgres_store, f\"b-{marker}\")"` | — |
| [SRC-851E7A87D6-L000035](../../tests/test_postgres_store.py#L35) | 35 | `"    text = f\"نبحث عن مورد لتجهيزات اختبار PostgreSQL {marker}\""` | — |
| [SRC-851E7A87D6-L000036](../../tests/test_postgres_store.py#L36) | 36 | `"    source_url = f\"https://example.com/postgres/{marker}\""` | — |
| [SRC-851E7A87D6-L000037](../../tests/test_postgres_store.py#L37) | 37 | `""` | — |
| [SRC-851E7A87D6-L000038](../../tests/test_postgres_store.py#L38) | 38 | `"    lead_a, created_a = postgres_store.add(text, source_url, tenant_id=tenant_a)"` | — |
| [SRC-851E7A87D6-L000039](../../tests/test_postgres_store.py#L39) | 39 | `"    lead_b, created_b = postgres_store.add(text, source_url, tenant_id=tenant_b)"` | — |
| [SRC-851E7A87D6-L000040](../../tests/test_postgres_store.py#L40) | 40 | `""` | — |
| [SRC-851E7A87D6-L000041](../../tests/test_postgres_store.py#L41) | 41 | `"    assert created_a is True"` | — |
| [SRC-851E7A87D6-L000042](../../tests/test_postgres_store.py#L42) | 42 | `"    assert created_b is True"` | — |
| [SRC-851E7A87D6-L000043](../../tests/test_postgres_store.py#L43) | 43 | `"    assert lead_a[\"id\"] != lead_b[\"id\"]"` | — |
| [SRC-851E7A87D6-L000044](../../tests/test_postgres_store.py#L44) | 44 | `"    assert [row[\"id\"] for row in postgres_store.list(tenant_id=tenant_a)] == [lead_a[\"id\"]]"` | — |
| [SRC-851E7A87D6-L000045](../../tests/test_postgres_store.py#L45) | 45 | `"    assert [row[\"id\"] for row in postgres_store.list(tenant_id=tenant_b)] == [lead_b[\"id\"]]"` | — |
| [SRC-851E7A87D6-L000046](../../tests/test_postgres_store.py#L46) | 46 | `""` | — |
| [SRC-851E7A87D6-L000047](../../tests/test_postgres_store.py#L47) | 47 | `"    duplicate, created_again = postgres_store.add("` | — |
| [SRC-851E7A87D6-L000048](../../tests/test_postgres_store.py#L48) | 48 | `"        text, source_url, tenant_id=tenant_a"` | — |
| [SRC-851E7A87D6-L000049](../../tests/test_postgres_store.py#L49) | 49 | `"    )"` | — |
| [SRC-851E7A87D6-L000050](../../tests/test_postgres_store.py#L50) | 50 | `"    assert created_again is False"` | — |
| [SRC-851E7A87D6-L000051](../../tests/test_postgres_store.py#L51) | 51 | `"    assert duplicate[\"id\"] == lead_a[\"id\"]"` | — |
| [SRC-851E7A87D6-L000052](../../tests/test_postgres_store.py#L52) | 52 | `""` | — |
| [SRC-851E7A87D6-L000053](../../tests/test_postgres_store.py#L53) | 53 | `"    assert postgres_store.update_status("` | — |
| [SRC-851E7A87D6-L000054](../../tests/test_postgres_store.py#L54) | 54 | `"        lead_a[\"id\"], \"qualified\", tenant_id=tenant_b"` | — |
| [SRC-851E7A87D6-L000055](../../tests/test_postgres_store.py#L55) | 55 | `"    ) is None"` | — |
| [SRC-851E7A87D6-L000056](../../tests/test_postgres_store.py#L56) | 56 | `"    updated = postgres_store.update_status("` | — |
| [SRC-851E7A87D6-L000057](../../tests/test_postgres_store.py#L57) | 57 | `"        lead_a[\"id\"], \"qualified\", tenant_id=tenant_a"` | — |
| [SRC-851E7A87D6-L000058](../../tests/test_postgres_store.py#L58) | 58 | `"    )"` | — |
| [SRC-851E7A87D6-L000059](../../tests/test_postgres_store.py#L59) | 59 | `"    assert updated[\"status\"] == \"qualified\""` | — |
| [SRC-851E7A87D6-L000060](../../tests/test_postgres_store.py#L60) | 60 | `"    assert postgres_store.list(\"qualified\", tenant_id=tenant_a)[0][\"id\"] == lead_a[\"id\"]"` | — |
| [SRC-851E7A87D6-L000061](../../tests/test_postgres_store.py#L61) | 61 | `"    assert postgres_store.list(tenant_id=tenant_b)[0][\"status\"] == \"new\""` | — |
| [SRC-851E7A87D6-L000062](../../tests/test_postgres_store.py#L62) | 62 | `""` | — |
| [SRC-851E7A87D6-L000063](../../tests/test_postgres_store.py#L63) | 63 | `""` | — |
| [SRC-851E7A87D6-L000064](../../tests/test_postgres_store.py#L64) | 64 | `"def test_postgres_tokens_sessions_and_reusable_workspace_records(postgres_store):"` | — |
| [SRC-851E7A87D6-L000065](../../tests/test_postgres_store.py#L65) | 65 | `"    marker = uuid.uuid4().hex"` | — |
| [SRC-851E7A87D6-L000066](../../tests/test_postgres_store.py#L66) | 66 | `"    tenant_id, user_id = _tenant_user(postgres_store, marker)"` | — |
| [SRC-851E7A87D6-L000067](../../tests/test_postgres_store.py#L67) | 67 | `"    token = f\"postgres-test-{marker}-\" + (\"T\" * 40)"` | — |
| [SRC-851E7A87D6-L000068](../../tests/test_postgres_store.py#L68) | 68 | `""` | — |
| [SRC-851E7A87D6-L000069](../../tests/test_postgres_store.py#L69) | 69 | `"    postgres_store.create_api_token(token, tenant_id, user_id, label=\"integration\")"` | — |
| [SRC-851E7A87D6-L000070](../../tests/test_postgres_store.py#L70) | 70 | `"    principal = postgres_store.resolve_api_token(token)"` | — |
| [SRC-851E7A87D6-L000071](../../tests/test_postgres_store.py#L71) | 71 | `"    assert principal == {\"tenant_id\": tenant_id, \"user_id\": user_id, \"role\": \"owner\"}"` | — |
| [SRC-851E7A87D6-L000072](../../tests/test_postgres_store.py#L72) | 72 | `""` | — |
| [SRC-851E7A87D6-L000073](../../tests/test_postgres_store.py#L73) | 73 | `"    created_session = postgres_store.create_web_session(token)"` | — |
| [SRC-851E7A87D6-L000074](../../tests/test_postgres_store.py#L74) | 74 | `"    assert created_session is not None"` | — |
| [SRC-851E7A87D6-L000075](../../tests/test_postgres_store.py#L75) | 75 | `"    session_id, session_principal = created_session"` | — |
| [SRC-851E7A87D6-L000076](../../tests/test_postgres_store.py#L76) | 76 | `"    assert session_principal == principal"` | — |
| [SRC-851E7A87D6-L000077](../../tests/test_postgres_store.py#L77) | 77 | `"    assert postgres_store.resolve_web_session(session_id) == principal"` | — |
| [SRC-851E7A87D6-L000078](../../tests/test_postgres_store.py#L78) | 78 | `"    assert postgres_store.revoke_web_session(session_id) is True"` | — |
| [SRC-851E7A87D6-L000079](../../tests/test_postgres_store.py#L79) | 79 | `"    assert postgres_store.resolve_web_session(session_id) is None"` | — |
| [SRC-851E7A87D6-L000080](../../tests/test_postgres_store.py#L80) | 80 | `""` | — |
| [SRC-851E7A87D6-L000081](../../tests/test_postgres_store.py#L81) | 81 | `"    profile_input = {"` | — |
| [SRC-851E7A87D6-L000082](../../tests/test_postgres_store.py#L82) | 82 | `"        \"product\": {\"name\": f\"PostgreSQL Widget {marker}\", \"aliases\": [\"Widget\"]},"` | — |
| [SRC-851E7A87D6-L000083](../../tests/test_postgres_store.py#L83) | 83 | `"        \"market\": {\"locations\": [\"Cairo\"], \"industries\": [\"Testing\"]},"` | — |
| [SRC-851E7A87D6-L000084](../../tests/test_postgres_store.py#L84) | 84 | `"    }"` | — |
| [SRC-851E7A87D6-L000085](../../tests/test_postgres_store.py#L85) | 85 | `"    profile = postgres_store.save_product_profile(profile_input, tenant_id=tenant_id)"` | — |
| [SRC-851E7A87D6-L000086](../../tests/test_postgres_store.py#L86) | 86 | `"    assert profile[\"name\"] == profile_input[\"product\"][\"name\"]"` | — |
| [SRC-851E7A87D6-L000087](../../tests/test_postgres_store.py#L87) | 87 | `"    assert postgres_store.get_product_profile("` | — |
| [SRC-851E7A87D6-L000088](../../tests/test_postgres_store.py#L88) | 88 | `"        profile[\"id\"], tenant_id=tenant_id"` | — |
| [SRC-851E7A87D6-L000089](../../tests/test_postgres_store.py#L89) | 89 | `"    )[\"profile\"] == profile_input"` | — |
| [SRC-851E7A87D6-L000090](../../tests/test_postgres_store.py#L90) | 90 | `"    assert postgres_store.list_product_profiles(tenant_id=tenant_id)[0][\"id\"] == profile[\"id\"]"` | — |
| [SRC-851E7A87D6-L000091](../../tests/test_postgres_store.py#L91) | 91 | `""` | — |
| [SRC-851E7A87D6-L000092](../../tests/test_postgres_store.py#L92) | 92 | `"    run = postgres_store.save_discovery_run("` | — |
| [SRC-851E7A87D6-L000093](../../tests/test_postgres_store.py#L93) | 93 | `"        profile[\"id\"],"` | — |
| [SRC-851E7A87D6-L000094](../../tests/test_postgres_store.py#L94) | 94 | `"        {"` | — |
| [SRC-851E7A87D6-L000095](../../tests/test_postgres_store.py#L95) | 95 | `"            \"answer\": \"تم العثور على طلب توريد معلن.\","` | — |
| [SRC-851E7A87D6-L000096](../../tests/test_postgres_store.py#L96) | 96 | `"            \"kind\": \"lead_discovery\","` | — |
| [SRC-851E7A87D6-L000097](../../tests/test_postgres_store.py#L97) | 97 | `"            \"search_queries\": [\"نبحث عن مورد\"],"` | — |
| [SRC-851E7A87D6-L000098](../../tests/test_postgres_store.py#L98) | 98 | `"            \"sources\": [{"` | — |
| [SRC-851E7A87D6-L000099](../../tests/test_postgres_store.py#L99) | 99 | `"                \"title\": \"طلب مورد تجريبي\","` | — |
| [SRC-851E7A87D6-L000100](../../tests/test_postgres_store.py#L100) | 100 | `"                \"url\": f\"https://example.com/demand/{marker}\","` | — |
| [SRC-851E7A87D6-L000101](../../tests/test_postgres_store.py#L101) | 101 | `"                \"snippet\": \"نبحث عن مورد لتوريد المنتج\","` | — |
| [SRC-851E7A87D6-L000102](../../tests/test_postgres_store.py#L102) | 102 | `"                \"platform\": \"web\","` | — |
| [SRC-851E7A87D6-L000103](../../tests/test_postgres_store.py#L103) | 103 | `"                \"lead_qualification\": \"public_demand_signal\","` | — |
| [SRC-851E7A87D6-L000104](../../tests/test_postgres_store.py#L104) | 104 | `"                \"lead_intent_evidence\": {"` | — |
| [SRC-851E7A87D6-L000105](../../tests/test_postgres_store.py#L105) | 105 | `"                    \"phrase\": \"نبحث عن مورد\","` | — |
| [SRC-851E7A87D6-L000106](../../tests/test_postgres_store.py#L106) | 106 | `"                    \"basis\": \"source_text\","` | — |
| [SRC-851E7A87D6-L000107](../../tests/test_postgres_store.py#L107) | 107 | `"                    \"signal_type\": \"direct_purchase_request\","` | — |
| [SRC-851E7A87D6-L000108](../../tests/test_postgres_store.py#L108) | 108 | `"                    \"product_fit\": \"unassessed\","` | — |
| [SRC-851E7A87D6-L000109](../../tests/test_postgres_store.py#L109) | 109 | `"                },"` | — |
| [SRC-851E7A87D6-L000110](../../tests/test_postgres_store.py#L110) | 110 | `"            }],"` | — |
| [SRC-851E7A87D6-L000111](../../tests/test_postgres_store.py#L111) | 111 | `"            \"search_report\": {\"search_outcome\": \"results_found\"},"` | — |
| [SRC-851E7A87D6-L000112](../../tests/test_postgres_store.py#L112) | 112 | `"        },"` | — |
| [SRC-851E7A87D6-L000113](../../tests/test_postgres_store.py#L113) | 113 | `"        tenant_id=tenant_id,"` | — |
| [SRC-851E7A87D6-L000114](../../tests/test_postgres_store.py#L114) | 114 | `"    )"` | — |
| [SRC-851E7A87D6-L000115](../../tests/test_postgres_store.py#L115) | 115 | `"    assert run[\"tenant_id\"] == tenant_id"` | — |
| [SRC-851E7A87D6-L000116](../../tests/test_postgres_store.py#L116) | 116 | `"    assert run[\"sources\"][0][\"lead_qualification\"] == \"public_demand_signal\""` | — |
| [SRC-851E7A87D6-L000117](../../tests/test_postgres_store.py#L117) | 117 | `"    assert postgres_store.get_discovery_run("` | — |
| [SRC-851E7A87D6-L000118](../../tests/test_postgres_store.py#L118) | 118 | `"        run[\"id\"], tenant_id=tenant_id"` | — |
| [SRC-851E7A87D6-L000119](../../tests/test_postgres_store.py#L119) | 119 | `"    )[\"id\"] == run[\"id\"]"` | — |
| [SRC-851E7A87D6-L000120](../../tests/test_postgres_store.py#L120) | 120 | `"    assert postgres_store.list_discovery_runs(tenant_id=tenant_id)[0][\"id\"] == run[\"id\"]"` | — |
| [SRC-851E7A87D6-L000121](../../tests/test_postgres_store.py#L121) | 121 | `""` | — |
| [SRC-851E7A87D6-L000122](../../tests/test_postgres_store.py#L122) | 122 | `"    saved_signal, created = postgres_store.save_discovery_signal("` | — |
| [SRC-851E7A87D6-L000123](../../tests/test_postgres_store.py#L123) | 123 | `"        run[\"id\"], 0, tenant_id=tenant_id"` | — |
| [SRC-851E7A87D6-L000124](../../tests/test_postgres_store.py#L124) | 124 | `"    )"` | — |
| [SRC-851E7A87D6-L000125](../../tests/test_postgres_store.py#L125) | 125 | `"    assert created is True"` | — |
| [SRC-851E7A87D6-L000126](../../tests/test_postgres_store.py#L126) | 126 | `"    assert saved_signal[\"tenant_id\"] == tenant_id"` | — |
| [SRC-851E7A87D6-L000127](../../tests/test_postgres_store.py#L127) | 127 | `"    assert postgres_store.revoke_api_token("` | — |
| [SRC-851E7A87D6-L000128](../../tests/test_postgres_store.py#L128) | 128 | `"        token, tenant_id=tenant_id, user_id=user_id"` | — |
| [SRC-851E7A87D6-L000129](../../tests/test_postgres_store.py#L129) | 129 | `"    ) is True"` | — |
| [SRC-851E7A87D6-L000130](../../tests/test_postgres_store.py#L130) | 130 | `"    assert postgres_store.resolve_api_token(token) is None"` | — |
| [SRC-851E7A87D6-L000131](../../tests/test_postgres_store.py#L131) | 131 | `""` | — |
| [SRC-851E7A87D6-L000132](../../tests/test_postgres_store.py#L132) | 132 | `""` | — |
| [SRC-851E7A87D6-L000133](../../tests/test_postgres_store.py#L133) | 133 | `"def test_postgres_placeholder_translation_skips_quoted_question_marks():"` | — |
| [SRC-851E7A87D6-L000134](../../tests/test_postgres_store.py#L134) | 134 | `"    sql = \"SELECT ?, '?' AS literal, \\\"?\\\" AS identifier, ? AS last_value\""` | — |
| [SRC-851E7A87D6-L000135](../../tests/test_postgres_store.py#L135) | 135 | `"    assert _qmark_to_psycopg(sql) == ("` | — |
| [SRC-851E7A87D6-L000136](../../tests/test_postgres_store.py#L136) | 136 | `"        \"SELECT %s, '?' AS literal, \\\"?\\\" AS identifier, %s AS last_value\""` | — |
| [SRC-851E7A87D6-L000137](../../tests/test_postgres_store.py#L137) | 137 | `"    )"` | — |
| [SRC-851E7A87D6-L000138](../../tests/test_postgres_store.py#L138) | 138 | `""` | — |
| [SRC-851E7A87D6-L000139](../../tests/test_postgres_store.py#L139) | 139 | `""` | — |
| [SRC-851E7A87D6-L000140](../../tests/test_postgres_store.py#L140) | 140 | `"def test_postgres_connection_adapter_converts_insert_or_ignore():"` | — |
| [SRC-851E7A87D6-L000141](../../tests/test_postgres_store.py#L141) | 141 | `"    class FakeConnection:"` | — |
| [SRC-851E7A87D6-L000142](../../tests/test_postgres_store.py#L142) | 142 | `"        statement = None"` | — |
| [SRC-851E7A87D6-L000143](../../tests/test_postgres_store.py#L143) | 143 | `"        params = None"` | — |
| [SRC-851E7A87D6-L000144](../../tests/test_postgres_store.py#L144) | 144 | `""` | — |
| [SRC-851E7A87D6-L000145](../../tests/test_postgres_store.py#L145) | 145 | `"        def execute(self, statement, params):"` | — |
| [SRC-851E7A87D6-L000146](../../tests/test_postgres_store.py#L146) | 146 | `"            self.statement = statement"` | — |
| [SRC-851E7A87D6-L000147](../../tests/test_postgres_store.py#L147) | 147 | `"            self.params = params"` | — |
| [SRC-851E7A87D6-L000148](../../tests/test_postgres_store.py#L148) | 148 | `"            return \"cursor\""` | — |
| [SRC-851E7A87D6-L000149](../../tests/test_postgres_store.py#L149) | 149 | `""` | — |
| [SRC-851E7A87D6-L000150](../../tests/test_postgres_store.py#L150) | 150 | `"    connection = FakeConnection()"` | — |
| [SRC-851E7A87D6-L000151](../../tests/test_postgres_store.py#L151) | 151 | `"    adapter = _PostgresConnection(connection)"` | — |
| [SRC-851E7A87D6-L000152](../../tests/test_postgres_store.py#L152) | 152 | `""` | — |
| [SRC-851E7A87D6-L000153](../../tests/test_postgres_store.py#L153) | 153 | `"    result = adapter.execute("` | — |
| [SRC-851E7A87D6-L000154](../../tests/test_postgres_store.py#L154) | 154 | `"        \"INSERT OR IGNORE INTO leads (id, note) VALUES (?, '?')\","` | — |
| [SRC-851E7A87D6-L000155](../../tests/test_postgres_store.py#L155) | 155 | `"        (\"lead-1\",),"` | — |
| [SRC-851E7A87D6-L000156](../../tests/test_postgres_store.py#L156) | 156 | `"    )"` | — |
| [SRC-851E7A87D6-L000157](../../tests/test_postgres_store.py#L157) | 157 | `""` | — |
| [SRC-851E7A87D6-L000158](../../tests/test_postgres_store.py#L158) | 158 | `"    assert result == \"cursor\""` | — |
| [SRC-851E7A87D6-L000159](../../tests/test_postgres_store.py#L159) | 159 | `"    assert connection.statement == ("` | — |
| [SRC-851E7A87D6-L000160](../../tests/test_postgres_store.py#L160) | 160 | `"        \"INSERT INTO leads (id, note) VALUES (%s, '?') ON CONFLICT DO NOTHING\""` | — |
| [SRC-851E7A87D6-L000161](../../tests/test_postgres_store.py#L161) | 161 | `"    )"` | — |
| [SRC-851E7A87D6-L000162](../../tests/test_postgres_store.py#L162) | 162 | `"    assert connection.params == (\"lead-1\",)"` | — |
| [SRC-851E7A87D6-L000163](../../tests/test_postgres_store.py#L163) | 163 | `""` | — |
| [SRC-851E7A87D6-L000164](../../tests/test_postgres_store.py#L164) | 164 | `""` | — |
| [SRC-851E7A87D6-L000165](../../tests/test_postgres_store.py#L165) | 165 | `"def test_postgres_database_url_rejects_unsupported_scheme():"` | — |
| [SRC-851E7A87D6-L000166](../../tests/test_postgres_store.py#L166) | 166 | `"    with pytest.raises(ValueError, match=\"PostgreSQL URL scheme\"):"` | — |
| [SRC-851E7A87D6-L000167](../../tests/test_postgres_store.py#L167) | 167 | `"        LeadStore(database_url=\"mysql://user:pass@example.com/db\")"` | — |
| [SRC-851E7A87D6-L000168](../../tests/test_postgres_store.py#L168) | 168 | `""` | — |
| [SRC-851E7A87D6-L000169](../../tests/test_postgres_store.py#L169) | 169 | `""` | — |
| [SRC-851E7A87D6-L000170](../../tests/test_postgres_store.py#L170) | 170 | `"def test_postgres_database_url_cannot_be_combined_with_sqlite_path(tmp_path):"` | — |
| [SRC-851E7A87D6-L000171](../../tests/test_postgres_store.py#L171) | 171 | `"    with pytest.raises(ValueError, match=\"either database_url or a SQLite path\"):"` | — |
| [SRC-851E7A87D6-L000172](../../tests/test_postgres_store.py#L172) | 172 | `"        LeadStore(tmp_path / \"local.sqlite3\", database_url=\"postgresql://user:pass@example.com/db\")"` | — |
| [SRC-851E7A87D6-L000173](../../tests/test_postgres_store.py#L173) | 173 | `""` | — |
| [SRC-851E7A87D6-L000174](../../tests/test_postgres_store.py#L174) | 174 | `"def test_postgres_records_survive_a_new_python_process(postgres_store):"` | — |
| [SRC-851E7A87D6-L000175](../../tests/test_postgres_store.py#L175) | 175 | `"    import json"` | — |
| [SRC-851E7A87D6-L000176](../../tests/test_postgres_store.py#L176) | 176 | `"    import subprocess"` | — |
| [SRC-851E7A87D6-L000177](../../tests/test_postgres_store.py#L177) | 177 | `"    import sys"` | — |
| [SRC-851E7A87D6-L000178](../../tests/test_postgres_store.py#L178) | 178 | `"    from pathlib import Path"` | — |
| [SRC-851E7A87D6-L000179](../../tests/test_postgres_store.py#L179) | 179 | `""` | — |
| [SRC-851E7A87D6-L000180](../../tests/test_postgres_store.py#L180) | 180 | `"    marker = uuid.uuid4().hex"` | — |
| [SRC-851E7A87D6-L000181](../../tests/test_postgres_store.py#L181) | 181 | `"    tenant_id, _user_id = _tenant_user(postgres_store, f\"restart-{marker}\")"` | — |
| [SRC-851E7A87D6-L000182](../../tests/test_postgres_store.py#L182) | 182 | `"    lead, created = postgres_store.add("` | — |
| [SRC-851E7A87D6-L000183](../../tests/test_postgres_store.py#L183) | 183 | `"        f\"نحتاج موردًا لنظام إنذار حريق {marker}\","` | — |
| [SRC-851E7A87D6-L000184](../../tests/test_postgres_store.py#L184) | 184 | `"        f\"https://example.com/postgres/restart/{marker}\","` | — |
| [SRC-851E7A87D6-L000185](../../tests/test_postgres_store.py#L185) | 185 | `"        tenant_id=tenant_id,"` | — |
| [SRC-851E7A87D6-L000186](../../tests/test_postgres_store.py#L186) | 186 | `"    )"` | — |
| [SRC-851E7A87D6-L000187](../../tests/test_postgres_store.py#L187) | 187 | `"    assert created is True"` | — |
| [SRC-851E7A87D6-L000188](../../tests/test_postgres_store.py#L188) | 188 | `"    profile = postgres_store.save_product_profile("` | — |
| [SRC-851E7A87D6-L000189](../../tests/test_postgres_store.py#L189) | 189 | `"        {"` | — |
| [SRC-851E7A87D6-L000190](../../tests/test_postgres_store.py#L190) | 190 | `"            \"product\": {\"name\": f\"PostgreSQL restart {marker}\", \"aliases\": [\"FACP\"]},"` | — |
| [SRC-851E7A87D6-L000191](../../tests/test_postgres_store.py#L191) | 191 | `"            \"market\": {\"locations\": [\"Cairo\"], \"industries\": [\"Manufacturing\"]},"` | — |
| [SRC-851E7A87D6-L000192](../../tests/test_postgres_store.py#L192) | 192 | `"        },"` | — |
| [SRC-851E7A87D6-L000193](../../tests/test_postgres_store.py#L193) | 193 | `"        tenant_id=tenant_id,"` | — |
| [SRC-851E7A87D6-L000194](../../tests/test_postgres_store.py#L194) | 194 | `"    )"` | — |
| [SRC-851E7A87D6-L000195](../../tests/test_postgres_store.py#L195) | 195 | `"    run = postgres_store.save_discovery_run("` | — |
| [SRC-851E7A87D6-L000196](../../tests/test_postgres_store.py#L196) | 196 | `"        profile[\"id\"],"` | — |
| [SRC-851E7A87D6-L000197](../../tests/test_postgres_store.py#L197) | 197 | `"        {"` | — |
| [SRC-851E7A87D6-L000198](../../tests/test_postgres_store.py#L198) | 198 | `"            \"answer\": \"تم حفظ عملية اكتشاف اختبارية.\","` | — |
| [SRC-851E7A87D6-L000199](../../tests/test_postgres_store.py#L199) | 199 | `"            \"kind\": \"lead_discovery\","` | — |
| [SRC-851E7A87D6-L000200](../../tests/test_postgres_store.py#L200) | 200 | `"            \"search_queries\": [\"نحتاج موردًا لنظام إنذار حريق\"],"` | — |
| [SRC-851E7A87D6-L000201](../../tests/test_postgres_store.py#L201) | 201 | `"            \"sources\": [{"` | — |
| [SRC-851E7A87D6-L000202](../../tests/test_postgres_store.py#L202) | 202 | `"                \"title\": \"طلب توريد اختباري\","` | — |
| [SRC-851E7A87D6-L000203](../../tests/test_postgres_store.py#L203) | 203 | `"                \"url\": f\"https://example.com/postgres/source/{marker}\","` | — |
| [SRC-851E7A87D6-L000204](../../tests/test_postgres_store.py#L204) | 204 | `"                \"snippet\": \"نحتاج موردًا لنظام إنذار حريق\","` | — |
| [SRC-851E7A87D6-L000205](../../tests/test_postgres_store.py#L205) | 205 | `"                \"lead_qualification\": \"public_demand_signal\","` | — |
| [SRC-851E7A87D6-L000206](../../tests/test_postgres_store.py#L206) | 206 | `"                \"lead_intent_evidence\": {"` | — |
| [SRC-851E7A87D6-L000207](../../tests/test_postgres_store.py#L207) | 207 | `"                    \"phrase\": \"نحتاج موردًا\","` | — |
| [SRC-851E7A87D6-L000208](../../tests/test_postgres_store.py#L208) | 208 | `"                    \"basis\": \"source_text\","` | — |
| [SRC-851E7A87D6-L000209](../../tests/test_postgres_store.py#L209) | 209 | `"                    \"signal_type\": \"direct_purchase_request\","` | — |
| [SRC-851E7A87D6-L000210](../../tests/test_postgres_store.py#L210) | 210 | `"                },"` | — |
| [SRC-851E7A87D6-L000211](../../tests/test_postgres_store.py#L211) | 211 | `"            }],"` | — |
| [SRC-851E7A87D6-L000212](../../tests/test_postgres_store.py#L212) | 212 | `"            \"search_report\": {\"search_outcome\": \"results_found\"},"` | — |
| [SRC-851E7A87D6-L000213](../../tests/test_postgres_store.py#L213) | 213 | `"        },"` | — |
| [SRC-851E7A87D6-L000214](../../tests/test_postgres_store.py#L214) | 214 | `"        tenant_id=tenant_id,"` | — |
| [SRC-851E7A87D6-L000215](../../tests/test_postgres_store.py#L215) | 215 | `"    )"` | — |
| [SRC-851E7A87D6-L000216](../../tests/test_postgres_store.py#L216) | 216 | `""` | — |
| [SRC-851E7A87D6-L000217](../../tests/test_postgres_store.py#L217) | 217 | `"    child_code = \"\"\""` | — |
| [SRC-851E7A87D6-L000218](../../tests/test_postgres_store.py#L218) | 218 | `"import json"` | — |
| [SRC-851E7A87D6-L000219](../../tests/test_postgres_store.py#L219) | 219 | `"import os"` | — |
| [SRC-851E7A87D6-L000220](../../tests/test_postgres_store.py#L220) | 220 | `"import sys"` | — |
| [SRC-851E7A87D6-L000221](../../tests/test_postgres_store.py#L221) | 221 | `"from agents.omarai import LeadStore"` | — |
| [SRC-851E7A87D6-L000222](../../tests/test_postgres_store.py#L222) | 222 | `"store = LeadStore(database_url=os.environ[\"OMARAI_TEST_DATABASE_URL\"])"` | — |
| [SRC-851E7A87D6-L000223](../../tests/test_postgres_store.py#L223) | 223 | `"tenant_id = sys.argv[1]"` | — |
| [SRC-851E7A87D6-L000224](../../tests/test_postgres_store.py#L224) | 224 | `"print(json.dumps({"` | — |
| [SRC-851E7A87D6-L000225](../../tests/test_postgres_store.py#L225) | 225 | `"    \"lead_ids\": [row[\"id\"] for row in store.list(tenant_id=tenant_id)],"` | — |
| [SRC-851E7A87D6-L000226](../../tests/test_postgres_store.py#L226) | 226 | `"    \"profile_ids\": [row[\"id\"] for row in store.list_product_profiles(tenant_id=tenant_id)],"` | — |
| [SRC-851E7A87D6-L000227](../../tests/test_postgres_store.py#L227) | 227 | `"    \"run_ids\": [row[\"id\"] for row in store.list_discovery_runs(tenant_id=tenant_id)],"` | — |
| [SRC-851E7A87D6-L000228](../../tests/test_postgres_store.py#L228) | 228 | `"}))"` | — |
| [SRC-851E7A87D6-L000229](../../tests/test_postgres_store.py#L229) | 229 | `"\"\"\""` | — |
| [SRC-851E7A87D6-L000230](../../tests/test_postgres_store.py#L230) | 230 | `"    repository_root = Path(__file__).resolve().parents[1]"` | — |
| [SRC-851E7A87D6-L000231](../../tests/test_postgres_store.py#L231) | 231 | `"    completed = subprocess.run("` | — |
| [SRC-851E7A87D6-L000232](../../tests/test_postgres_store.py#L232) | 232 | `"        [sys.executable, \"-c\", child_code, tenant_id],"` | — |
| [SRC-851E7A87D6-L000233](../../tests/test_postgres_store.py#L233) | 233 | `"        cwd=repository_root,"` | — |
| [SRC-851E7A87D6-L000234](../../tests/test_postgres_store.py#L234) | 234 | `"        env=os.environ.copy(),"` | — |
| [SRC-851E7A87D6-L000235](../../tests/test_postgres_store.py#L235) | 235 | `"        check=True,"` | — |
| [SRC-851E7A87D6-L000236](../../tests/test_postgres_store.py#L236) | 236 | `"        capture_output=True,"` | — |
| [SRC-851E7A87D6-L000237](../../tests/test_postgres_store.py#L237) | 237 | `"        text=True,"` | — |
| [SRC-851E7A87D6-L000238](../../tests/test_postgres_store.py#L238) | 238 | `"    )"` | — |
| [SRC-851E7A87D6-L000239](../../tests/test_postgres_store.py#L239) | 239 | `"    persisted = json.loads(completed.stdout)"` | — |
| [SRC-851E7A87D6-L000240](../../tests/test_postgres_store.py#L240) | 240 | `""` | — |
| [SRC-851E7A87D6-L000241](../../tests/test_postgres_store.py#L241) | 241 | `"    assert persisted[\"lead_ids\"] == [lead[\"id\"]]"` | — |
| [SRC-851E7A87D6-L000242](../../tests/test_postgres_store.py#L242) | 242 | `"    assert persisted[\"profile_ids\"] == [profile[\"id\"]]"` | — |
| [SRC-851E7A87D6-L000243](../../tests/test_postgres_store.py#L243) | 243 | `"    assert persisted[\"run_ids\"] == [run[\"id\"]]"` | — |
## اختبارات

### FILE-8AC00E92F4 — [tests/test_prospects_dashboard.py](../../tests/test_prospects_dashboard.py#L1)

- النوع: **Python**
- نطاق الفهرسة: جرد الملف + AST Python

| كود السطر | السطر | النص الكامل للسطر | كود الوسم |
|---|---:|---|---|
| [SRC-8AC00E92F4-L000001](../../tests/test_prospects_dashboard.py#L1) | 1 | `"\"\"\"HTTP route regression tests for the live prospects dashboard.\"\"\""` | — |
| [SRC-8AC00E92F4-L000002](../../tests/test_prospects_dashboard.py#L2) | 2 | `"from __future__ import annotations"` | — |
| [SRC-8AC00E92F4-L000003](../../tests/test_prospects_dashboard.py#L3) | 3 | `""` | — |
| [SRC-8AC00E92F4-L000004](../../tests/test_prospects_dashboard.py#L4) | 4 | `"import threading"` | — |
| [SRC-8AC00E92F4-L000005](../../tests/test_prospects_dashboard.py#L5) | 5 | `"from collections import defaultdict, deque"` | — |
| [SRC-8AC00E92F4-L000006](../../tests/test_prospects_dashboard.py#L6) | 6 | `"from http.server import ThreadingHTTPServer"` | — |
| [SRC-8AC00E92F4-L000007](../../tests/test_prospects_dashboard.py#L7) | 7 | `"from urllib.request import urlopen"` | — |
| [SRC-8AC00E92F4-L000008](../../tests/test_prospects_dashboard.py#L8) | 8 | `""` | — |
| [SRC-8AC00E92F4-L000009](../../tests/test_prospects_dashboard.py#L9) | 9 | `"import pytest"` | — |
| [SRC-8AC00E92F4-L000010](../../tests/test_prospects_dashboard.py#L10) | 10 | `""` | — |
| [SRC-8AC00E92F4-L000011](../../tests/test_prospects_dashboard.py#L11) | 11 | `"from agents.omarai import LeadStore"` | — |
| [SRC-8AC00E92F4-L000012](../../tests/test_prospects_dashboard.py#L12) | 12 | `"from api.omarai import Handler"` | — |
| [SRC-8AC00E92F4-L000013](../../tests/test_prospects_dashboard.py#L13) | 13 | `""` | — |
| [SRC-8AC00E92F4-L000014](../../tests/test_prospects_dashboard.py#L14) | 14 | `""` | — |
| [SRC-8AC00E92F4-L000015](../../tests/test_prospects_dashboard.py#L15) | 15 | `"@pytest.fixture"` | — |
| [SRC-8AC00E92F4-L000016](../../tests/test_prospects_dashboard.py#L16) | 16 | `"def prospects_api(tmp_path, monkeypatch):"` | — |
| [SRC-8AC00E92F4-L000017](../../tests/test_prospects_dashboard.py#L17) | 17 | `"    monkeypatch.setenv(\"OMARAI_ALLOW_LOOPBACK_AUTH\", \"1\")"` | — |
| [SRC-8AC00E92F4-L000018](../../tests/test_prospects_dashboard.py#L18) | 18 | `"    monkeypatch.delenv(\"OMARAI_PUBLIC_DEPLOYMENT\", raising=False)"` | — |
| [SRC-8AC00E92F4-L000019](../../tests/test_prospects_dashboard.py#L19) | 19 | `"    previous_store = Handler.store"` | — |
| [SRC-8AC00E92F4-L000020](../../tests/test_prospects_dashboard.py#L20) | 20 | `"    previous_times = Handler._request_times"` | — |
| [SRC-8AC00E92F4-L000021](../../tests/test_prospects_dashboard.py#L21) | 21 | `"    previous_cleanup = Handler._rate_last_cleanup"` | — |
| [SRC-8AC00E92F4-L000022](../../tests/test_prospects_dashboard.py#L22) | 22 | `"    Handler.store = LeadStore(tmp_path / \"prospects.sqlite3\")"` | — |
| [SRC-8AC00E92F4-L000023](../../tests/test_prospects_dashboard.py#L23) | 23 | `"    Handler._request_times = defaultdict(deque)"` | — |
| [SRC-8AC00E92F4-L000024](../../tests/test_prospects_dashboard.py#L24) | 24 | `"    Handler._rate_last_cleanup = 0.0"` | — |
| [SRC-8AC00E92F4-L000025](../../tests/test_prospects_dashboard.py#L25) | 25 | `"    server = ThreadingHTTPServer((\"127.0.0.1\", 0), Handler)"` | — |
| [SRC-8AC00E92F4-L000026](../../tests/test_prospects_dashboard.py#L26) | 26 | `"    thread = threading.Thread(target=server.serve_forever, daemon=True)"` | — |
| [SRC-8AC00E92F4-L000027](../../tests/test_prospects_dashboard.py#L27) | 27 | `"    thread.start()"` | — |
| [SRC-8AC00E92F4-L000028](../../tests/test_prospects_dashboard.py#L28) | 28 | `"    try:"` | — |
| [SRC-8AC00E92F4-L000029](../../tests/test_prospects_dashboard.py#L29) | 29 | `"        yield f\"http://127.0.0.1:{server.server_port}\""` | — |
| [SRC-8AC00E92F4-L000030](../../tests/test_prospects_dashboard.py#L30) | 30 | `"    finally:"` | — |
| [SRC-8AC00E92F4-L000031](../../tests/test_prospects_dashboard.py#L31) | 31 | `"        server.shutdown()"` | — |
| [SRC-8AC00E92F4-L000032](../../tests/test_prospects_dashboard.py#L32) | 32 | `"        server.server_close()"` | — |
| [SRC-8AC00E92F4-L000033](../../tests/test_prospects_dashboard.py#L33) | 33 | `"        thread.join(timeout=3)"` | — |
| [SRC-8AC00E92F4-L000034](../../tests/test_prospects_dashboard.py#L34) | 34 | `"        Handler.store = previous_store"` | — |
| [SRC-8AC00E92F4-L000035](../../tests/test_prospects_dashboard.py#L35) | 35 | `"        Handler._request_times = previous_times"` | — |
| [SRC-8AC00E92F4-L000036](../../tests/test_prospects_dashboard.py#L36) | 36 | `"        Handler._rate_last_cleanup = previous_cleanup"` | — |
| [SRC-8AC00E92F4-L000037](../../tests/test_prospects_dashboard.py#L37) | 37 | `""` | — |
| [SRC-8AC00E92F4-L000038](../../tests/test_prospects_dashboard.py#L38) | 38 | `""` | — |
| [SRC-8AC00E92F4-L000039](../../tests/test_prospects_dashboard.py#L39) | 39 | `"def test_prospects_dashboard_is_served_by_the_application(prospects_api):"` | — |
| [SRC-8AC00E92F4-L000040](../../tests/test_prospects_dashboard.py#L40) | 40 | `"    with urlopen(prospects_api + \"/prospects\", timeout=3) as response:"` | — |
| [SRC-8AC00E92F4-L000041](../../tests/test_prospects_dashboard.py#L41) | 41 | `"        body = response.read().decode(\"utf-8\")"` | — |
| [SRC-8AC00E92F4-L000042](../../tests/test_prospects_dashboard.py#L42) | 42 | `"        assert response.status == 200"` | — |
| [SRC-8AC00E92F4-L000043](../../tests/test_prospects_dashboard.py#L43) | 43 | `"        assert response.headers.get_content_type() == \"text/html\""` | — |
| [SRC-8AC00E92F4-L000044](../../tests/test_prospects_dashboard.py#L44) | 44 | `"        assert 'lang=\"ar\" dir=\"rtl\"' in body"` | — |
| [SRC-8AC00E92F4-L000045](../../tests/test_prospects_dashboard.py#L45) | 45 | `"        assert \"'/api/leads?limit=500'\" in body"` | — |
| [SRC-8AC00E92F4-L000046](../../tests/test_prospects_dashboard.py#L46) | 46 | `"        assert \"localStorage\" not in body"` | — |
| [SRC-8AC00E92F4-L000047](../../tests/test_prospects_dashboard.py#L47) | 47 | `"        assert \"sessionStorage\" not in body"` | — |
| [SRC-8AC00E92F4-L000048](../../tests/test_prospects_dashboard.py#L48) | 48 | `"        assert \"fonts.googleapis.com\" not in body"` | — |
## اختبارات

### FILE-3F58489BE1 — [tests/test_prospects_ui_regressions.py](../../tests/test_prospects_ui_regressions.py#L1)

- النوع: **Python**
- نطاق الفهرسة: جرد الملف + AST Python

| كود السطر | السطر | النص الكامل للسطر | كود الوسم |
|---|---:|---|---|
| [SRC-3F58489BE1-L000001](../../tests/test_prospects_ui_regressions.py#L1) | 1 | `"from __future__ import annotations"` | — |
| [SRC-3F58489BE1-L000002](../../tests/test_prospects_ui_regressions.py#L2) | 2 | `""` | — |
| [SRC-3F58489BE1-L000003](../../tests/test_prospects_ui_regressions.py#L3) | 3 | `"import re"` | — |
| [SRC-3F58489BE1-L000004](../../tests/test_prospects_ui_regressions.py#L4) | 4 | `"from pathlib import Path"` | — |
| [SRC-3F58489BE1-L000005](../../tests/test_prospects_ui_regressions.py#L5) | 5 | `""` | — |
| [SRC-3F58489BE1-L000006](../../tests/test_prospects_ui_regressions.py#L6) | 6 | `""` | — |
| [SRC-3F58489BE1-L000007](../../tests/test_prospects_ui_regressions.py#L7) | 7 | `"ROOT = Path(__file__).resolve().parents[1] / \"web\""` | — |
| [SRC-3F58489BE1-L000008](../../tests/test_prospects_ui_regressions.py#L8) | 8 | `""` | — |
| [SRC-3F58489BE1-L000009](../../tests/test_prospects_ui_regressions.py#L9) | 9 | `""` | — |
| [SRC-3F58489BE1-L000010](../../tests/test_prospects_ui_regressions.py#L10) | 10 | `"def inline_script() -> str:"` | — |
| [SRC-3F58489BE1-L000011](../../tests/test_prospects_ui_regressions.py#L11) | 11 | `"    html = (ROOT / \"prospects.html\").read_text(encoding=\"utf-8\")"` | — |
| [SRC-3F58489BE1-L000012](../../tests/test_prospects_ui_regressions.py#L12) | 12 | `"    scripts = re.findall(r\"<script[^>]*>([\\s\\S]*?)</script\\s*>\", html, re.IGNORECASE)"` | — |
| [SRC-3F58489BE1-L000013](../../tests/test_prospects_ui_regressions.py#L13) | 13 | `"    assert scripts, \"prospects.html must contain its application script\""` | — |
| [SRC-3F58489BE1-L000014](../../tests/test_prospects_ui_regressions.py#L14) | 14 | `"    return \"\\n\".join(scripts)"` | — |
| [SRC-3F58489BE1-L000015](../../tests/test_prospects_ui_regressions.py#L15) | 15 | `""` | — |
| [SRC-3F58489BE1-L000016](../../tests/test_prospects_ui_regressions.py#L16) | 16 | `""` | — |
| [SRC-3F58489BE1-L000017](../../tests/test_prospects_ui_regressions.py#L17) | 17 | `"def function_source(script: str, name: str) -> str:"` | — |
| [SRC-3F58489BE1-L000018](../../tests/test_prospects_ui_regressions.py#L18) | 18 | `"    match = re.search("` | — |
| [SRC-3F58489BE1-L000019](../../tests/test_prospects_ui_regressions.py#L19) | 19 | `"        rf\"(?:async\\s+)?function\\s+{re.escape(name)}\\s*\\([^)]*\\)\\s*\\{{\","` | — |
| [SRC-3F58489BE1-L000020](../../tests/test_prospects_ui_regressions.py#L20) | 20 | `"        script,"` | — |
| [SRC-3F58489BE1-L000021](../../tests/test_prospects_ui_regressions.py#L21) | 21 | `"    )"` | — |
| [SRC-3F58489BE1-L000022](../../tests/test_prospects_ui_regressions.py#L22) | 22 | `"    assert match, f\"function {name} must exist\""` | — |
| [SRC-3F58489BE1-L000023](../../tests/test_prospects_ui_regressions.py#L23) | 23 | `"    next_function = re.search("` | — |
| [SRC-3F58489BE1-L000024](../../tests/test_prospects_ui_regressions.py#L24) | 24 | `"        r\"\\n(?:async\\s+)?function\\s+[A-Za-z_$]\", script[match.end():]"` | — |
| [SRC-3F58489BE1-L000025](../../tests/test_prospects_ui_regressions.py#L25) | 25 | `"    )"` | — |
| [SRC-3F58489BE1-L000026](../../tests/test_prospects_ui_regressions.py#L26) | 26 | `"    end = match.end() + next_function.start() if next_function else len(script)"` | — |
| [SRC-3F58489BE1-L000027](../../tests/test_prospects_ui_regressions.py#L27) | 27 | `"    return script[match.start():end]"` | — |
| [SRC-3F58489BE1-L000028](../../tests/test_prospects_ui_regressions.py#L28) | 28 | `""` | — |
| [SRC-3F58489BE1-L000029](../../tests/test_prospects_ui_regressions.py#L29) | 29 | `""` | — |
| [SRC-3F58489BE1-L000030](../../tests/test_prospects_ui_regressions.py#L30) | 30 | `"def test_prospects_api_discards_responses_from_an_expired_session():"` | — |
| [SRC-3F58489BE1-L000031](../../tests/test_prospects_ui_regressions.py#L31) | 31 | `"    body = function_source(inline_script(), \"api\")"` | — |
| [SRC-3F58489BE1-L000032](../../tests/test_prospects_ui_regressions.py#L32) | 32 | `"    assert \"const requestSessionVersion=state.sessionVersion\" in body"` | — |
| [SRC-3F58489BE1-L000033](../../tests/test_prospects_ui_regressions.py#L33) | 33 | `"    assert \"state.sessionVersion!==requestSessionVersion\" in body"` | — |
| [SRC-3F58489BE1-L000034](../../tests/test_prospects_ui_regressions.py#L34) | 34 | `"    assert \"clearProspectsSession({showLogin:true\" in body"` | — |
| [SRC-3F58489BE1-L000035](../../tests/test_prospects_ui_regressions.py#L35) | 35 | `""` | — |
| [SRC-3F58489BE1-L000036](../../tests/test_prospects_ui_regressions.py#L36) | 36 | `""` | — |
| [SRC-3F58489BE1-L000037](../../tests/test_prospects_ui_regressions.py#L37) | 37 | `"def test_session_invalidation_clears_tenant_scoped_ui_state_and_detail():"` | — |
| [SRC-3F58489BE1-L000038](../../tests/test_prospects_ui_regressions.py#L38) | 38 | `"    body = function_source(inline_script(), \"clearProspectsSession\")"` | — |
| [SRC-3F58489BE1-L000039](../../tests/test_prospects_ui_regressions.py#L39) | 39 | `"    for required in ("` | — |
| [SRC-3F58489BE1-L000040](../../tests/test_prospects_ui_regressions.py#L40) | 40 | `"        \"state.sessionVersion+=1\","` | — |
| [SRC-3F58489BE1-L000041](../../tests/test_prospects_ui_regressions.py#L41) | 41 | `"        \"state.role=''\","` | — |
| [SRC-3F58489BE1-L000042](../../tests/test_prospects_ui_regressions.py#L42) | 42 | `"        \"state.leads=[]\","` | — |
| [SRC-3F58489BE1-L000043](../../tests/test_prospects_ui_regressions.py#L43) | 43 | `"        \"state.filtered=[]\","` | — |
| [SRC-3F58489BE1-L000044](../../tests/test_prospects_ui_regressions.py#L44) | 44 | `"        \"state.active=null\","` | — |
| [SRC-3F58489BE1-L000045](../../tests/test_prospects_ui_regressions.py#L45) | 45 | `"        \"$('#detailBack').classList.remove('open')\","` | — |
| [SRC-3F58489BE1-L000046](../../tests/test_prospects_ui_regressions.py#L46) | 46 | `"        \"$('#detail').replaceChildren()\","` | — |
| [SRC-3F58489BE1-L000047](../../tests/test_prospects_ui_regressions.py#L47) | 47 | `"        \"$('#statusEditor').replaceChildren()\","` | — |
| [SRC-3F58489BE1-L000048](../../tests/test_prospects_ui_regressions.py#L48) | 48 | `"        \"render()\","` | — |
| [SRC-3F58489BE1-L000049](../../tests/test_prospects_ui_regressions.py#L49) | 49 | `"        \"if(showLogin)$('#auth').classList.add('open')\","` | — |
| [SRC-3F58489BE1-L000050](../../tests/test_prospects_ui_regressions.py#L50) | 50 | `"    ):"` | — |
| [SRC-3F58489BE1-L000051](../../tests/test_prospects_ui_regressions.py#L51) | 51 | `"        assert required in body"` | — |
| [SRC-3F58489BE1-L000052](../../tests/test_prospects_ui_regressions.py#L52) | 52 | `""` | — |
| [SRC-3F58489BE1-L000053](../../tests/test_prospects_ui_regressions.py#L53) | 53 | `""` | — |
| [SRC-3F58489BE1-L000054](../../tests/test_prospects_ui_regressions.py#L54) | 54 | `"def test_prospects_load_does_not_apply_or_surface_a_stale_session_failure():"` | — |
| [SRC-3F58489BE1-L000055](../../tests/test_prospects_ui_regressions.py#L55) | 55 | `"    body = function_source(inline_script(), \"load\")"` | — |
| [SRC-3F58489BE1-L000056](../../tests/test_prospects_ui_regressions.py#L56) | 56 | `"    assert \"const requestSessionVersion=state.sessionVersion,requestId=++state.loadSequence\" in body"` | — |
| [SRC-3F58489BE1-L000057](../../tests/test_prospects_ui_regressions.py#L57) | 57 | `"    guard = \"if(state.sessionVersion!==requestSessionVersion\|\|state.loadSequence!==requestId)return false\""` | — |
| [SRC-3F58489BE1-L000058](../../tests/test_prospects_ui_regressions.py#L58) | 58 | `"    assert body.count(guard) == 2"` | — |
| [SRC-3F58489BE1-L000059](../../tests/test_prospects_ui_regressions.py#L59) | 59 | `"    assert body.index(guard) < body.index(\"state.leads=Array.isArray\")"` | — |
| [SRC-3F58489BE1-L000060](../../tests/test_prospects_ui_regressions.py#L60) | 60 | `"    assert body.rindex(guard) < body.index(\"connection(false\")"` | — |
| [SRC-3F58489BE1-L000061](../../tests/test_prospects_ui_regressions.py#L61) | 61 | `""` | — |
| [SRC-3F58489BE1-L000062](../../tests/test_prospects_ui_regressions.py#L62) | 62 | `""` | — |
| [SRC-3F58489BE1-L000063](../../tests/test_prospects_ui_regressions.py#L63) | 63 | `"def test_prospects_session_reset_invalidates_in_flight_loads():"` | — |
| [SRC-3F58489BE1-L000064](../../tests/test_prospects_ui_regressions.py#L64) | 64 | `"    state = inline_script().split(\"state={\", 1)[1].split(\"};let toastTimer\", 1)[0]"` | — |
| [SRC-3F58489BE1-L000065](../../tests/test_prospects_ui_regressions.py#L65) | 65 | `"    reset = function_source(inline_script(), \"clearProspectsSession\")"` | — |
| [SRC-3F58489BE1-L000066](../../tests/test_prospects_ui_regressions.py#L66) | 66 | `"    assert \"loadSequence:0\" in state"` | — |
| [SRC-3F58489BE1-L000067](../../tests/test_prospects_ui_regressions.py#L67) | 67 | `"    assert \"state.loadSequence+=1\" in reset"` | — |
| [SRC-3F58489BE1-L000068](../../tests/test_prospects_ui_regressions.py#L68) | 68 | `""` | — |
| [SRC-3F58489BE1-L000069](../../tests/test_prospects_ui_regressions.py#L69) | 69 | `""` | — |
| [SRC-3F58489BE1-L000070](../../tests/test_prospects_ui_regressions.py#L70) | 70 | `"def test_prospects_login_invalidates_pending_requests_before_authenticating():"` | — |
| [SRC-3F58489BE1-L000071](../../tests/test_prospects_ui_regressions.py#L71) | 71 | `"    script = inline_script()"` | — |
| [SRC-3F58489BE1-L000072](../../tests/test_prospects_ui_regressions.py#L72) | 72 | `"    handler = script.split(\"$('#login').addEventListener\", 1)[1].split(\"$('#logout').addEventListener\", 1)[0]"` | — |
| [SRC-3F58489BE1-L000073](../../tests/test_prospects_ui_regressions.py#L73) | 73 | `"    assert \"requestSessionVersion=clearProspectsSession({showLogin:true,message:''})\" in handler"` | — |
| [SRC-3F58489BE1-L000074](../../tests/test_prospects_ui_regressions.py#L74) | 74 | `"    assert \"if(state.sessionVersion!==requestSessionVersion)return\" in handler"` | — |
| [SRC-3F58489BE1-L000075](../../tests/test_prospects_ui_regressions.py#L75) | 75 | `"    assert handler.index(\"clearProspectsSession()\") < handler.index(\"await bootstrap()\")"` | — |
| [SRC-3F58489BE1-L000076](../../tests/test_prospects_ui_regressions.py#L76) | 76 | `""` | — |
| [SRC-3F58489BE1-L000077](../../tests/test_prospects_ui_regressions.py#L77) | 77 | `""` | — |
| [SRC-3F58489BE1-L000078](../../tests/test_prospects_ui_regressions.py#L78) | 78 | `"def test_prospects_dashboard_exposes_server_side_logout_and_clears_local_data():"` | — |
| [SRC-3F58489BE1-L000079](../../tests/test_prospects_ui_regressions.py#L79) | 79 | `"    script = inline_script()"` | — |
| [SRC-3F58489BE1-L000080](../../tests/test_prospects_ui_regressions.py#L80) | 80 | `"    logout = function_source(script, \"logout\")"` | — |
| [SRC-3F58489BE1-L000081](../../tests/test_prospects_ui_regressions.py#L81) | 81 | `"    assert \"api('/api/session/logout'\" in logout"` | — |
| [SRC-3F58489BE1-L000082](../../tests/test_prospects_ui_regressions.py#L82) | 82 | `"    assert \"clearProspectsSession({showLogin:true\" in logout"` | — |
| [SRC-3F58489BE1-L000083](../../tests/test_prospects_ui_regressions.py#L83) | 83 | `"    assert \"تعذر تأكيد إبطال الجلسة على الخادم\" in script"` | — |
| [SRC-3F58489BE1-L000084](../../tests/test_prospects_ui_regressions.py#L84) | 84 | `"    assert 'id=\"logout\"' in (ROOT / \"prospects.html\").read_text(encoding=\"utf-8\")"` | — |
| [SRC-3F58489BE1-L000085](../../tests/test_prospects_ui_regressions.py#L85) | 85 | `""` | — |
| [SRC-3F58489BE1-L000086](../../tests/test_prospects_ui_regressions.py#L86) | 86 | `""` | — |
| [SRC-3F58489BE1-L000087](../../tests/test_prospects_ui_regressions.py#L87) | 87 | `"def test_prospects_dashboard_never_injects_lead_text_as_html_and_opens_links_safely():"` | — |
| [SRC-3F58489BE1-L000088](../../tests/test_prospects_ui_regressions.py#L88) | 88 | `"    script = inline_script()"` | — |
| [SRC-3F58489BE1-L000089](../../tests/test_prospects_ui_regressions.py#L89) | 89 | `"    assert \"innerHTML\" not in script"` | — |
| [SRC-3F58489BE1-L000090](../../tests/test_prospects_ui_regressions.py#L90) | 90 | `"    assert \"textContent\" in script"` | — |
| [SRC-3F58489BE1-L000091](../../tests/test_prospects_ui_regressions.py#L91) | 91 | `"    assert \"['https:','http:'].includes(u.protocol)\" in script"` | — |
| [SRC-3F58489BE1-L000092](../../tests/test_prospects_ui_regressions.py#L92) | 92 | `"    assert \"a.rel='noopener noreferrer'\" in script"` | — |
## اختبارات

### FILE-B106ADC5EF — [tests/test_proxy_origin.py](../../tests/test_proxy_origin.py#L1)

- النوع: **Python**
- نطاق الفهرسة: جرد الملف + AST Python

| كود السطر | السطر | النص الكامل للسطر | كود الوسم |
|---|---:|---|---|
| [SRC-B106ADC5EF-L000001](../../tests/test_proxy_origin.py#L1) | 1 | `"\"\"\"Regression tests for the proxy-aware Origin check. OMARAI-PROXY-ORIGIN-PATCH\"\"\""` | — |
| [SRC-B106ADC5EF-L000002](../../tests/test_proxy_origin.py#L2) | 2 | `"from __future__ import annotations"` | — |
| [SRC-B106ADC5EF-L000003](../../tests/test_proxy_origin.py#L3) | 3 | `"import http.client"` | — |
| [SRC-B106ADC5EF-L000004](../../tests/test_proxy_origin.py#L4) | 4 | `"import threading"` | — |
| [SRC-B106ADC5EF-L000005](../../tests/test_proxy_origin.py#L5) | 5 | `"from http.server import ThreadingHTTPServer"` | — |
| [SRC-B106ADC5EF-L000006](../../tests/test_proxy_origin.py#L6) | 6 | `"import pytest"` | — |
| [SRC-B106ADC5EF-L000007](../../tests/test_proxy_origin.py#L7) | 7 | `"from agents.omarai import LeadStore"` | — |
| [SRC-B106ADC5EF-L000008](../../tests/test_proxy_origin.py#L8) | 8 | `"from api.omarai import Handler"` | — |
| [SRC-B106ADC5EF-L000009](../../tests/test_proxy_origin.py#L9) | 9 | `""` | — |
| [SRC-B106ADC5EF-L000010](../../tests/test_proxy_origin.py#L10) | 10 | `"TOKEN = \"t\" * 40"` | — |
| [SRC-B106ADC5EF-L000011](../../tests/test_proxy_origin.py#L11) | 11 | `"PUBLIC_NAME = \"app-1234.hosting.example\""` | — |
| [SRC-B106ADC5EF-L000012](../../tests/test_proxy_origin.py#L12) | 12 | `""` | — |
| [SRC-B106ADC5EF-L000013](../../tests/test_proxy_origin.py#L13) | 13 | `"@pytest.fixture"` | — |
| [SRC-B106ADC5EF-L000014](../../tests/test_proxy_origin.py#L14) | 14 | `"def port(tmp_path, monkeypatch):"` | — |
| [SRC-B106ADC5EF-L000015](../../tests/test_proxy_origin.py#L15) | 15 | `"    monkeypatch.setenv(\"OMARAI_PUBLIC_DEPLOYMENT\", \"1\")"` | — |
| [SRC-B106ADC5EF-L000016](../../tests/test_proxy_origin.py#L16) | 16 | `"    monkeypatch.setenv(\"OMARAI_ACCESS_TOKEN\", TOKEN)"` | — |
| [SRC-B106ADC5EF-L000017](../../tests/test_proxy_origin.py#L17) | 17 | `"    # The public host is explicitly configured; do not infer it from a client header."` | — |
| [SRC-B106ADC5EF-L000018](../../tests/test_proxy_origin.py#L18) | 18 | `"    monkeypatch.setenv(\"OMARAI_ALLOWED_ORIGINS\", \"https://\" + PUBLIC_NAME)"` | — |
| [SRC-B106ADC5EF-L000019](../../tests/test_proxy_origin.py#L19) | 19 | `"    monkeypatch.setattr(Handler, \"store\", LeadStore(tmp_path / \"origin-test.sqlite3\"))"` | — |
| [SRC-B106ADC5EF-L000020](../../tests/test_proxy_origin.py#L20) | 20 | `"    monkeypatch.setattr(Handler, \"RATE_LIMIT_REQUESTS\", 10_000)"` | — |
| [SRC-B106ADC5EF-L000021](../../tests/test_proxy_origin.py#L21) | 21 | `"    server = ThreadingHTTPServer((\"127.0.0.1\", 0), Handler)"` | — |
| [SRC-B106ADC5EF-L000022](../../tests/test_proxy_origin.py#L22) | 22 | `"    thread = threading.Thread(target=server.serve_forever, daemon=True)"` | — |
| [SRC-B106ADC5EF-L000023](../../tests/test_proxy_origin.py#L23) | 23 | `"    thread.start()"` | — |
| [SRC-B106ADC5EF-L000024](../../tests/test_proxy_origin.py#L24) | 24 | `"    try:"` | — |
| [SRC-B106ADC5EF-L000025](../../tests/test_proxy_origin.py#L25) | 25 | `"        yield server.server_port"` | — |
| [SRC-B106ADC5EF-L000026](../../tests/test_proxy_origin.py#L26) | 26 | `"    finally:"` | — |
| [SRC-B106ADC5EF-L000027](../../tests/test_proxy_origin.py#L27) | 27 | `"        server.shutdown()"` | — |
| [SRC-B106ADC5EF-L000028](../../tests/test_proxy_origin.py#L28) | 28 | `"        server.server_close()"` | — |
| [SRC-B106ADC5EF-L000029](../../tests/test_proxy_origin.py#L29) | 29 | `"        thread.join(timeout=3)"` | — |
| [SRC-B106ADC5EF-L000030](../../tests/test_proxy_origin.py#L30) | 30 | `""` | — |
| [SRC-B106ADC5EF-L000031](../../tests/test_proxy_origin.py#L31) | 31 | `"def call(port, method, extra):"` | — |
| [SRC-B106ADC5EF-L000032](../../tests/test_proxy_origin.py#L32) | 32 | `"    body = b'{\"question\": \"x\"}' if method == \"POST\" else b\"\""` | — |
| [SRC-B106ADC5EF-L000033](../../tests/test_proxy_origin.py#L33) | 33 | `"    headers = {\"Content-Type\": \"application/json\", \"Authorization\": \"Bearer \" + TOKEN, **extra}"` | — |
| [SRC-B106ADC5EF-L000034](../../tests/test_proxy_origin.py#L34) | 34 | `"    connection = http.client.HTTPConnection(\"127.0.0.1\", port, timeout=5)"` | — |
| [SRC-B106ADC5EF-L000035](../../tests/test_proxy_origin.py#L35) | 35 | `"    connection.putrequest(method, \"/api/ask\", skip_host=True)"` | — |
| [SRC-B106ADC5EF-L000036](../../tests/test_proxy_origin.py#L36) | 36 | `"    for name, value in headers.items():"` | — |
| [SRC-B106ADC5EF-L000037](../../tests/test_proxy_origin.py#L37) | 37 | `"        connection.putheader(name, value)"` | — |
| [SRC-B106ADC5EF-L000038](../../tests/test_proxy_origin.py#L38) | 38 | `"    connection.putheader(\"Content-Length\", str(len(body)))"` | — |
| [SRC-B106ADC5EF-L000039](../../tests/test_proxy_origin.py#L39) | 39 | `"    connection.endheaders()"` | — |
| [SRC-B106ADC5EF-L000040](../../tests/test_proxy_origin.py#L40) | 40 | `"    if body:"` | — |
| [SRC-B106ADC5EF-L000041](../../tests/test_proxy_origin.py#L41) | 41 | `"        connection.send(body)"` | — |
| [SRC-B106ADC5EF-L000042](../../tests/test_proxy_origin.py#L42) | 42 | `"    response = connection.getresponse()"` | — |
| [SRC-B106ADC5EF-L000043](../../tests/test_proxy_origin.py#L43) | 43 | `"    response.read()"` | — |
| [SRC-B106ADC5EF-L000044](../../tests/test_proxy_origin.py#L44) | 44 | `"    connection.close()"` | — |
| [SRC-B106ADC5EF-L000045](../../tests/test_proxy_origin.py#L45) | 45 | `"    return response.status"` | — |
| [SRC-B106ADC5EF-L000046](../../tests/test_proxy_origin.py#L46) | 46 | `""` | — |
| [SRC-B106ADC5EF-L000047](../../tests/test_proxy_origin.py#L47) | 47 | `"ALLOWED_SHAPES = {"` | — |
| [SRC-B106ADC5EF-L000048](../../tests/test_proxy_origin.py#L48) | 48 | `"    \"proxy keeps Host, forwards https\": {\"Host\": PUBLIC_NAME, \"X-Forwarded-Proto\": \"https\"},"` | — |
| [SRC-B106ADC5EF-L000049](../../tests/test_proxy_origin.py#L49) | 49 | `"    \"proxy keeps Host, sends no proto header\": {\"Host\": PUBLIC_NAME},"` | — |
| [SRC-B106ADC5EF-L000050](../../tests/test_proxy_origin.py#L50) | 50 | `"    \"proxy forwards plain http\": {\"Host\": PUBLIC_NAME, \"X-Forwarded-Proto\": \"http\"},"` | — |
| [SRC-B106ADC5EF-L000051](../../tests/test_proxy_origin.py#L51) | 51 | `"    \"proxy rewrites Host, public name in X-Forwarded-Host\": {"` | — |
| [SRC-B106ADC5EF-L000052](../../tests/test_proxy_origin.py#L52) | 52 | `"        \"Host\": \"127.0.0.1:8000\", \"X-Forwarded-Host\": PUBLIC_NAME, \"X-Forwarded-Proto\": \"http\"},"` | — |
| [SRC-B106ADC5EF-L000053](../../tests/test_proxy_origin.py#L53) | 53 | `"}"` | — |
| [SRC-B106ADC5EF-L000054](../../tests/test_proxy_origin.py#L54) | 54 | `""` | — |
| [SRC-B106ADC5EF-L000055](../../tests/test_proxy_origin.py#L55) | 55 | `"@pytest.mark.parametrize(\"shape\", ALLOWED_SHAPES)"` | — |
| [SRC-B106ADC5EF-L000056](../../tests/test_proxy_origin.py#L56) | 56 | `"def test_own_origin_is_accepted_behind_a_proxy(port, shape):"` | — |
| [SRC-B106ADC5EF-L000057](../../tests/test_proxy_origin.py#L57) | 57 | `"    headers = {**ALLOWED_SHAPES[shape], \"Origin\": \"https://\" + PUBLIC_NAME}"` | — |
| [SRC-B106ADC5EF-L000058](../../tests/test_proxy_origin.py#L58) | 58 | `"    assert call(port, \"POST\", headers) == 200"` | — |
| [SRC-B106ADC5EF-L000059](../../tests/test_proxy_origin.py#L59) | 59 | `"    assert call(port, \"OPTIONS\", {k: v for k, v in headers.items() if k != \"Authorization\"}) == 204"` | — |
| [SRC-B106ADC5EF-L000060](../../tests/test_proxy_origin.py#L60) | 60 | `""` | — |
| [SRC-B106ADC5EF-L000061](../../tests/test_proxy_origin.py#L61) | 61 | `"@pytest.mark.parametrize(\"shape\", ALLOWED_SHAPES)"` | — |
| [SRC-B106ADC5EF-L000062](../../tests/test_proxy_origin.py#L62) | 62 | `"def test_a_foreign_site_is_still_refused(port, shape):"` | — |
| [SRC-B106ADC5EF-L000063](../../tests/test_proxy_origin.py#L63) | 63 | `"    headers = {**ALLOWED_SHAPES[shape], \"Origin\": \"https://evil.example\"}"` | — |
| [SRC-B106ADC5EF-L000064](../../tests/test_proxy_origin.py#L64) | 64 | `"    assert call(port, \"POST\", headers) == 403"` | — |
| [SRC-B106ADC5EF-L000065](../../tests/test_proxy_origin.py#L65) | 65 | `"    assert call(port, \"OPTIONS\", headers) == 403"` | — |
| [SRC-B106ADC5EF-L000066](../../tests/test_proxy_origin.py#L66) | 66 | `""` | — |
| [SRC-B106ADC5EF-L000067](../../tests/test_proxy_origin.py#L67) | 67 | `"def test_configured_origin_still_works_without_any_proxy_headers(port, monkeypatch):"` | — |
| [SRC-B106ADC5EF-L000068](../../tests/test_proxy_origin.py#L68) | 68 | `"    monkeypatch.setenv(\"OMARAI_ALLOWED_ORIGINS\", \"https://frontend.example\")"` | — |
| [SRC-B106ADC5EF-L000069](../../tests/test_proxy_origin.py#L69) | 69 | `"    headers = {\"Host\": \"127.0.0.1:8000\", \"Origin\": \"https://frontend.example\"}"` | — |
| [SRC-B106ADC5EF-L000070](../../tests/test_proxy_origin.py#L70) | 70 | `"    assert call(port, \"POST\", headers) == 200"` | — |
| [SRC-B106ADC5EF-L000071](../../tests/test_proxy_origin.py#L71) | 71 | `""` | — |
| [SRC-B106ADC5EF-L000072](../../tests/test_proxy_origin.py#L72) | 72 | `"def test_spoofed_forwarded_host_cannot_add_an_unapproved_origin(port):"` | — |
| [SRC-B106ADC5EF-L000073](../../tests/test_proxy_origin.py#L73) | 73 | `"    \"\"\"A client-supplied X-Forwarded-Host must not expand the CORS allowlist.\"\"\""` | — |
| [SRC-B106ADC5EF-L000074](../../tests/test_proxy_origin.py#L74) | 74 | `"    headers = {"` | — |
| [SRC-B106ADC5EF-L000075](../../tests/test_proxy_origin.py#L75) | 75 | `"        \"Host\": \"127.0.0.1:8000\","` | — |
| [SRC-B106ADC5EF-L000076](../../tests/test_proxy_origin.py#L76) | 76 | `"        \"X-Forwarded-Host\": \"evil.example\","` | — |
| [SRC-B106ADC5EF-L000077](../../tests/test_proxy_origin.py#L77) | 77 | `"        \"X-Forwarded-Proto\": \"https\","` | — |
| [SRC-B106ADC5EF-L000078](../../tests/test_proxy_origin.py#L78) | 78 | `"        \"Origin\": \"https://evil.example\","` | — |
| [SRC-B106ADC5EF-L000079](../../tests/test_proxy_origin.py#L79) | 79 | `"    }"` | — |
| [SRC-B106ADC5EF-L000080](../../tests/test_proxy_origin.py#L80) | 80 | `"    assert call(port, \"POST\", headers) == 403"` | — |
| [SRC-B106ADC5EF-L000081](../../tests/test_proxy_origin.py#L81) | 81 | `"    assert call("` | — |
| [SRC-B106ADC5EF-L000082](../../tests/test_proxy_origin.py#L82) | 82 | `"        port,"` | — |
| [SRC-B106ADC5EF-L000083](../../tests/test_proxy_origin.py#L83) | 83 | `"        \"OPTIONS\","` | — |
| [SRC-B106ADC5EF-L000084](../../tests/test_proxy_origin.py#L84) | 84 | `"        {key: value for key, value in headers.items() if key != \"Authorization\"},"` | — |
| [SRC-B106ADC5EF-L000085](../../tests/test_proxy_origin.py#L85) | 85 | `"    ) == 403"` | — |
| [SRC-B106ADC5EF-L000086](../../tests/test_proxy_origin.py#L86) | 86 | `""` | — |
## اختبارات

### FILE-3D0DE98F65 — [tests/test_question_requirement_loop.py](../../tests/test_question_requirement_loop.py#L1)

- النوع: **Python**
- نطاق الفهرسة: جرد الملف + AST Python

| كود السطر | السطر | النص الكامل للسطر | كود الوسم |
|---|---:|---|---|
| [SRC-3D0DE98F65-L000001](../../tests/test_question_requirement_loop.py#L1) | 1 | `"from __future__ import annotations"` | — |
| [SRC-3D0DE98F65-L000002](../../tests/test_question_requirement_loop.py#L2) | 2 | `""` | — |
| [SRC-3D0DE98F65-L000003](../../tests/test_question_requirement_loop.py#L3) | 3 | `"import json"` | — |
| [SRC-3D0DE98F65-L000004](../../tests/test_question_requirement_loop.py#L4) | 4 | `""` | — |
| [SRC-3D0DE98F65-L000005](../../tests/test_question_requirement_loop.py#L5) | 5 | `"from agents.answer_validation import audit_answer_integrity, build_requirement_evidence_ledger"` | — |
| [SRC-3D0DE98F65-L000006](../../tests/test_question_requirement_loop.py#L6) | 6 | `"from agents.research import ("` | — |
| [SRC-3D0DE98F65-L000007](../../tests/test_question_requirement_loop.py#L7) | 7 | `"    MAX_PLAN_QUERIES,"` | — |
| [SRC-3D0DE98F65-L000008](../../tests/test_question_requirement_loop.py#L8) | 8 | `"    extract_question_coverage_targets,"` | — |
| [SRC-3D0DE98F65-L000009](../../tests/test_question_requirement_loop.py#L9) | 9 | `"    fallback_plan,"` | — |
| [SRC-3D0DE98F65-L000010](../../tests/test_question_requirement_loop.py#L10) | 10 | `"    validate_plan,"` | — |
| [SRC-3D0DE98F65-L000011](../../tests/test_question_requirement_loop.py#L11) | 11 | `")"` | — |
| [SRC-3D0DE98F65-L000012](../../tests/test_question_requirement_loop.py#L12) | 12 | `"from agents.web_agent import WebAgent"` | — |
| [SRC-3D0DE98F65-L000013](../../tests/test_question_requirement_loop.py#L13) | 13 | `""` | — |
| [SRC-3D0DE98F65-L000014](../../tests/test_question_requirement_loop.py#L14) | 14 | `""` | — |
| [SRC-3D0DE98F65-L000015](../../tests/test_question_requirement_loop.py#L15) | 15 | `"QUESTION = \"قارن بين iPhone 17 وSamsung S26 من حيث السعر والبطارية والكاميرا\""` | — |
| [SRC-3D0DE98F65-L000016](../../tests/test_question_requirement_loop.py#L16) | 16 | `""` | — |
| [SRC-3D0DE98F65-L000017](../../tests/test_question_requirement_loop.py#L17) | 17 | `""` | — |
| [SRC-3D0DE98F65-L000018](../../tests/test_question_requirement_loop.py#L18) | 18 | `"def test_compound_question_extracts_each_explicit_criterion() -> None:"` | — |
| [SRC-3D0DE98F65-L000019](../../tests/test_question_requirement_loop.py#L19) | 19 | `"    assert extract_question_coverage_targets(QUESTION) == [\"السعر\", \"البطارية\", \"الكاميرا\"]"` | — |
| [SRC-3D0DE98F65-L000020](../../tests/test_question_requirement_loop.py#L20) | 20 | `""` | — |
| [SRC-3D0DE98F65-L000021](../../tests/test_question_requirement_loop.py#L21) | 21 | `""` | — |
| [SRC-3D0DE98F65-L000022](../../tests/test_question_requirement_loop.py#L22) | 22 | `"def test_fallback_plan_assigns_a_bounded_query_to_every_criterion() -> None:"` | — |
| [SRC-3D0DE98F65-L000023](../../tests/test_question_requirement_loop.py#L23) | 23 | `"    plan = fallback_plan(QUESTION)"` | — |
| [SRC-3D0DE98F65-L000024](../../tests/test_question_requirement_loop.py#L24) | 24 | `"    requirement_queries = plan[\"requirement_queries\"]"` | — |
| [SRC-3D0DE98F65-L000025](../../tests/test_question_requirement_loop.py#L25) | 25 | `"    assert [item[\"target\"] for item in requirement_queries] == [\"السعر\", \"البطارية\", \"الكاميرا\"]"` | — |
| [SRC-3D0DE98F65-L000026](../../tests/test_question_requirement_loop.py#L26) | 26 | `"    assert all(item[\"query\"] in plan[\"queries\"] for item in requirement_queries)"` | — |
| [SRC-3D0DE98F65-L000027](../../tests/test_question_requirement_loop.py#L27) | 27 | `"    assert len(plan[\"queries\"]) <= MAX_PLAN_QUERIES"` | — |
| [SRC-3D0DE98F65-L000028](../../tests/test_question_requirement_loop.py#L28) | 28 | `"    assert all(item[\"target\"] in item[\"query\"] for item in requirement_queries)"` | — |
| [SRC-3D0DE98F65-L000029](../../tests/test_question_requirement_loop.py#L29) | 29 | `""` | — |
| [SRC-3D0DE98F65-L000030](../../tests/test_question_requirement_loop.py#L30) | 30 | `""` | — |
| [SRC-3D0DE98F65-L000031](../../tests/test_question_requirement_loop.py#L31) | 31 | `"def test_validated_model_plan_cannot_drop_mandatory_criterion_queries() -> None:"` | — |
| [SRC-3D0DE98F65-L000032](../../tests/test_question_requirement_loop.py#L32) | 32 | `"    fallback = fallback_plan(QUESTION)"` | — |
| [SRC-3D0DE98F65-L000033](../../tests/test_question_requirement_loop.py#L33) | 33 | `"    candidate = {"` | — |
| [SRC-3D0DE98F65-L000034](../../tests/test_question_requirement_loop.py#L34) | 34 | `"        \"queries\": [\"iPhone 17 Samsung S26 reviews\"],"` | — |
| [SRC-3D0DE98F65-L000035](../../tests/test_question_requirement_loop.py#L35) | 35 | `"        \"social_focus\": False,"` | — |
| [SRC-3D0DE98F65-L000036](../../tests/test_question_requirement_loop.py#L36) | 36 | `"        \"freshness\": \"any\","` | — |
| [SRC-3D0DE98F65-L000037](../../tests/test_question_requirement_loop.py#L37) | 37 | `"        \"depth\": \"deep\","` | — |
| [SRC-3D0DE98F65-L000038](../../tests/test_question_requirement_loop.py#L38) | 38 | `"        \"platforms\": [],"` | — |
| [SRC-3D0DE98F65-L000039](../../tests/test_question_requirement_loop.py#L39) | 39 | `"    }"` | — |
| [SRC-3D0DE98F65-L000040](../../tests/test_question_requirement_loop.py#L40) | 40 | `""` | — |
| [SRC-3D0DE98F65-L000041](../../tests/test_question_requirement_loop.py#L41) | 41 | `"    validated = validate_plan(candidate, QUESTION)"` | — |
| [SRC-3D0DE98F65-L000042](../../tests/test_question_requirement_loop.py#L42) | 42 | `""` | — |
| [SRC-3D0DE98F65-L000043](../../tests/test_question_requirement_loop.py#L43) | 43 | `"    assert validated[\"coverage_targets\"] == fallback[\"coverage_targets\"]"` | — |
| [SRC-3D0DE98F65-L000044](../../tests/test_question_requirement_loop.py#L44) | 44 | `"    assert validated[\"requirement_queries\"] == fallback[\"requirement_queries\"]"` | — |
| [SRC-3D0DE98F65-L000045](../../tests/test_question_requirement_loop.py#L45) | 45 | `"    assert all(item[\"query\"] in validated[\"queries\"] for item in fallback[\"requirement_queries\"])"` | — |
| [SRC-3D0DE98F65-L000046](../../tests/test_question_requirement_loop.py#L46) | 46 | `"    assert len(validated[\"queries\"]) <= MAX_PLAN_QUERIES"` | — |
| [SRC-3D0DE98F65-L000047](../../tests/test_question_requirement_loop.py#L47) | 47 | `""` | — |
| [SRC-3D0DE98F65-L000048](../../tests/test_question_requirement_loop.py#L48) | 48 | `""` | — |
| [SRC-3D0DE98F65-L000049](../../tests/test_question_requirement_loop.py#L49) | 49 | `"def test_model_planner_cannot_replace_every_criterion_with_one_generic_query(monkeypatch) -> None:"` | — |
| [SRC-3D0DE98F65-L000050](../../tests/test_question_requirement_loop.py#L50) | 50 | `"    agent = WebAgent()"` | — |
| [SRC-3D0DE98F65-L000051](../../tests/test_question_requirement_loop.py#L51) | 51 | `"    agent.api_key = \"test-key\""` | — |
| [SRC-3D0DE98F65-L000052](../../tests/test_question_requirement_loop.py#L52) | 52 | `"    monkeypatch.setattr("` | — |
| [SRC-3D0DE98F65-L000053](../../tests/test_question_requirement_loop.py#L53) | 53 | `"        agent,"` | — |
| [SRC-3D0DE98F65-L000054](../../tests/test_question_requirement_loop.py#L54) | 54 | `"        \"_request_completion\","` | — |
| [SRC-3D0DE98F65-L000055](../../tests/test_question_requirement_loop.py#L55) | 55 | `"        lambda *args, **kwargs: json.dumps("` | — |
| [SRC-3D0DE98F65-L000056](../../tests/test_question_requirement_loop.py#L56) | 56 | `"            {"` | — |
| [SRC-3D0DE98F65-L000057](../../tests/test_question_requirement_loop.py#L57) | 57 | `"                \"queries\": [\"iPhone Samsung review\"],"` | — |
| [SRC-3D0DE98F65-L000058](../../tests/test_question_requirement_loop.py#L58) | 58 | `"                \"social_focus\": False,"` | — |
| [SRC-3D0DE98F65-L000059](../../tests/test_question_requirement_loop.py#L59) | 59 | `"                \"freshness\": \"any\","` | — |
| [SRC-3D0DE98F65-L000060](../../tests/test_question_requirement_loop.py#L60) | 60 | `"                \"depth\": \"deep\","` | — |
| [SRC-3D0DE98F65-L000061](../../tests/test_question_requirement_loop.py#L61) | 61 | `"                \"platforms\": [],"` | — |
| [SRC-3D0DE98F65-L000062](../../tests/test_question_requirement_loop.py#L62) | 62 | `"            }"` | — |
