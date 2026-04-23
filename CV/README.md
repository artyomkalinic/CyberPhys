## Итоги

- Среди библиотечных baseline-моделей немного лучший результат показала `FPN-mit_b1` (`mIoU = 0.3836`) по сравнению с `UNet-ResNet34` (`mIoU = 0.3802`)

- Применение техник improved baseline дало прирост для обеих библиотечных моделей:
  - `UNet + aug + DiceCE` достиг `mIoU = 0.3973`
  - `FPN-mit_b1 + aug + DiceCE + lower LR` достиг `mIoU = 0.3934`

- Наилучшей библиотечной моделью по итогам экспериментов стала `UNet + aug + DiceCE`

- Среди самописных baseline-моделей лучшей оказалась `MyUNet` (`mIoU = 0.3546`), заметно опередив `TinyTransformerSeg` (`mIoU = 0.2282`).
- Это показывает, что в данной задаче классическая encoder-decoder CNN-архитектура оказалась значительно эффективнее упрощённой transformer-like модели.

- Добавление лучших техник improved baseline улучшило обе самописные модели:
  - `MyUNet + aug + DiceCE` достиг `mIoU = 0.3704`;
  - `TinyTransformerSeg + aug + DiceCE + lower LR` достиг `mIoU = 0.2330`

- Улучшение для `MyUNet` оказалось заметным, тогда как для `TinyTransformerSeg` прирост был минимальным.

- В целом библиотечные модели из `segmentation_models.pytorch` остаются сильнее самописных реализаций. При этом `MyUNet` показал сравнительно конкурентоспособный результат и оказался ближе всего к библиотечным baseline-моделям.

- Самой слабой моделью по итогам всех экспериментов стал `TinyTransformerSeg`, что указывает на недостаточность его упрощённой архитектуры для данной задачи без более серьёзной доработки.

| Stage | Model | mIoU | mDice | pixel_acc |
|---|---|---:|---:|---:|
| Baseline library | UNet-ResNet34 | 0.3802 | 0.4939 | 0.7982 |
| Baseline library | FPN-mit_b1 | 0.3836 | 0.4974 | 0.8016 |
| Improved library | UNet + aug + DiceCE | 0.3973 | 0.5162 | 0.8003 |
| Improved library | FPN-mit_b1 + aug + DiceCE + lower LR | 0.3934 | 0.5119 | 0.7982 |
| Self-implemented baseline | MyUNet | 0.3546 | 0.4599 | 0.7990 |
| Self-implemented baseline | TinyTransformerSeg | 0.2282 | 0.3048 | 0.7055 |
| Self-implemented improved | MyUNet + aug + DiceCE | 0.3704 | 0.4828 | 0.7973 |
| Self-implemented improved | TinyTransformerSeg + aug + DiceCE + lower LR | 0.2330 | 0.3093 | 0.7105 |