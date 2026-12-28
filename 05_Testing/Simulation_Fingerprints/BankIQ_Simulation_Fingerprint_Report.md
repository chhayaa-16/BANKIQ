# BankIQ Simulation Output Fingerprint Report

**Generated at:** 2026-12-28 07:46:11 UTC

## Simulation Configuration

- Customers: 100
- Simulation Start: 2024-01-01
- Simulation Months: 6
- Simulation End: 2024-07-01
- Random Seed: 2026
- Worker Processes: 1

## Table Fingerprints

| Table Name | Rows | Columns | Data SHA256 | Schema SHA256 |
|---|---:|---:|---|---|
| branch_master | 21 | 9 | `073dd2913e7b2a8b26caa0a86ed276158cb23e1ba6a0a8d05a32ff3129b3d133` | `950c5105d4025fa8e8381886ab81d3bee52cccdc0634b9ee9690a06e181dd3f2` |
| customer_master | 100 | 17 | `e6b2caf405c18ee8f7e341a1b898d44aea98f6a21020b10b6556eb37bccec0d4` | `c984adf43288656332bf8c00f11d58472c0c944cbdd1723257ff9c4157645307` |
| account_master | 110 | 10 | `405241d31249717700e5c69d6d5f76213846c40038b727085da785e918670229` | `a29e93e38c0d8679401b6445758dddd0d9b62fa6632335805cfdf83efc057d9e` |
| card_portfolio | 136 | 11 | `deaa30851a7b913155f365be3d28e1a3e749cbfd6fa76c1a2999fc6d4871a211` | `cdd7acb89ce71bf8bf6bd138d136c7bba4424a4fe9890c77e89136dacfca2978` |
| loan_master | 31 | 13 | `4bf92e2673d88006bf79fd08e7c550a0fb8139a24b1f1c50743e0fe4cab12c3e` | `51089d28c64e9b696cbc3d92d8aff27f8c67b135027b7dc4807ac13a656aa5c4` |
| churn_simulation_state | 100 | 7 | `938d6b0476e45b284c48cc04cacb50678769a1e21d14c64521074b08e68ce0c7` | `c0975a4c728818aec96de39faa678454b0410cde9c30d097bfe2193165bb4428` |
| customer_complaints | 29 | 13 | `887462d2da89f2053a52df16d81ebe99c32afcb71ae6b0ac52e7fab3e1b4cfd6` | `bb9dd3cbcf73b7ec7d03108854b2875045edc7e98da7f4321498ba98e4d59de6` |
| customer_feedback | 16 | 8 | `4eecca15068a9c28e8c54fa87404c09967b8d3405a3cb84ce173af39461208a1` | `94edbffa2459c3b41bd676406b12a12f5d2ad5df887a6ad47e97f15acf807045` |
| customer_churn_label | 2,336 | 6 | `4993598d2babd494c74748e734aa198de399e4c762d636a72b19b696f8063aff` | `80ab95b87b1b820e09dfa6bcbc5851b92ae83792b6a2c3e635453316d19a3874` |
| churn_feature_snapshot | 0 | 21 | `acb95a99f27e86f4084fcbb290ce7440c6a891d06cec5cf348d10685dd68e8c6` | `3ab91c7e5ca82038606ad1082a76f967fac85c41d37f1bf38fd8daa87f7728b8` |
| account_monthly_snapshot | 646 | 13 | `79497c811010ad316627864344e5976fab8081ba6e8f5dec2f24ae6983847e7f` | `45570073d77a41a6a276740f5a9cb6fce709c6721ec4aea00187eb8e84ec05fd` |
| card_monthly_snapshot | 797 | 11 | `7632ace3f463ea70bb207e573841a75b1fbac3b4570440902f69c8a390082863` | `7ac88d5303dd400e40b1c7c365ae9181a5acbf3147b4fe37e563a875c3ab5ee5` |
| loan_monthly_snapshot | 173 | 12 | `28c838b79a5740fcd8419a48bde7b086a7fe2a8463d1e1b679f5dcf506d6498d` | `f8127916c68e7803229cb5175839100d3599eabbb0b273422a85d021b0d83268` |
| product_holdings_monthly | 588 | 13 | `aa3de0fba34a513c8ec37633ead77a7be06529040392f5ad488b4bce8b9250d6` | `a7e1eb26fded94efda32bb5d012fe6574cc5fc56b566a7bea41dfb9025f850aa` |
| transaction_fact | 3,785 | 20 | `910ad08eb9a8cba7a8ed63ce1b42addd3fd5b227493600b302d5df7ae3e7d40d` | `6c76b63fc452ba4bb7ffe004eb993f9c4ddcb06b7384cf62851b32c101b2b976` |
| customer_monthly_activity | 588 | 18 | `b77a22df38f12cb42a2b3cb437fbdd91eed437705b81e1476f61d1191859d490` | `6c64c0f18b6ab6d7923767b152993a28e454befce13130486404462ae32509a9` |
| digital_engagement_monthly | 588 | 13 | `59d33d12dfb6ceed3aaa3216c8a857fae5dc9eb4b846c7c7730240a5b795eda4` | `f388229c38fe876393d48711396cd25f6b0fddfdf3bf54200bb3121cc1462e39` |

**Total Tables:** 17

## Notes

- Data SHA256 represents the serialized DataFrame.
- Schema SHA256 represents ordered column names and data types.
- Zero-row tables are included in this report.
