<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Сопровождение страницы репозитория Moonwell

Каталог содержит исходники и инструменты для оформления GitHub-страницы проекта: модульный исходный баннер, манифест порядка слоёв, сборщик и правила обслуживания.

## Границы каталога

Корневые `README.md` и `README.en-US.md` остаются в корне: GitHub использует их как автоматические точки входа на страницу репозитория. Они ссылаются на готовый локальный баннер из этого каталога.

Общая галерея `examples/media/`, стартовая страница GitHub Pages `index.html`, центральный реестр `ASSET_PROVENANCE.toml` и нормативная документация `docs/` сохраняют собственное назначение и не дублируются здесь.

## Состав

```text
repository-page/
├── README.md
├── README.en-US.md
├── assets/
│   ├── moonwell-repository-banner.svg       # собранный SVG для README
│   └── banner/
│       └── layers/                          # исходные семантические слои
├── banner/
│   └── manifest.toml                        # размер, метаданные, порядок слоёв
└── tools/
    └── build_banner.py                      # сборка и проверка результата
```

## Модульное построение баннера

Баннер — единая композиция с общим холстом `1200 × 400`, а не набор независимых иллюстраций. Каждый модуль является самостоятельным SVG-файлом с теми же размерами и `viewBox`. Слои собираются в фиксированном порядке из `banner/manifest.toml`.

| Слой | Содержание |
| --- | --- |
| `assets/banner/layers/01-atmosphere.svg` | Atmosphere, shared gradients, night sky and light haze. |
| `assets/banner/layers/02-celestial.svg` | Sparse stars, one shooting star and the crescent moon. |
| `assets/banner/layers/03-wordmark.svg` | The single Moonwell wordmark. |
| `assets/banner/layers/04-distant-landscape.svg` | Distant ridges, forest silhouette and middle hills. |
| `assets/banner/layers/05-waterline.svg` | Spring water and the continuous far shoreline. |
| `assets/banner/layers/06-archway.svg` | Refined stone archway with radial masonry and footings. |
| `assets/banner/layers/07-reflection.svg` | Moonlight reflected in broken ripples. |
| `assets/banner/layers/08-foreground.svg` | Near bank, contact-shadowed stones and shoreline vegetation. |

Градиенты и общие определения принадлежат первому слою. Последующие слои используют их по идентификаторам; идентификаторы SVG должны быть уникальными во всей собранной композиции. Не следует добавлять внешние шрифты, изображения, ссылки, скрипты или сетевые зависимости.

## Сборка и проверка

Из корня репозитория:

```sh
python3 repository-page/tools/build_banner.py
python3 repository-page/tools/build_banner.py --check
```

Обычный запуск собирает готовый SVG для корневых README. Режим `--check` ничего не изменяет и возвращает ошибку, если итоговый файл отличается от исходных слоёв или манифеста.

После изменения слоя проверь его пропорции и порядок наложения на полном баннере, обнови при необходимости запись в `ASSET_PROVENANCE.toml`, затем выполни сборку и проверки проекта:

```sh
python3 -m unittest discover --start-directory tests --verbose
python3 scripts/check_project.py
```

Каждый SVG-слой и итоговый SVG зарегистрированы в центральном реестре и имеют SPDX-заголовок. Тесты проверяют наличие слоёв, порядок сборки, уникальность SVG ID, отсутствие внешнего содержимого и синхронизацию результата. Итоговый SVG хранится в репозитории, чтобы GitHub мог отображать его напрямую без выполнения сборщика.
