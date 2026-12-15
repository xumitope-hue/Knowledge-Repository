# 瓦片资源/Tile Assets

## 十块地砖需要十个文件吗/Reuse a Single Tile Asset

从 Project 拖一张练习用 Sprite 到调色板并保存生成的 Tile。用这一块连续刷三格。用 Select 工具依次选三个位置，看 Inspector 的 Tile 字段。

三个格可以引用同一份 Tile 资源。现在只用橡皮擦掉中间那格，再看看两边和 Project。两边仍在，资源仍可继续使用。

> [!tip]- 结果没对上时，先看这里
> 想让一块地砖永久有独特外观，先分辨是改某一格、改共用 Tile，还是要另建一份资源。练习时别直接改多个场景都在用的原始图片。

瓦片资源（Tile Asset）是可以反复绘制到不同格子的项目资源。地图格子记录所用的瓦片资源引用（TileBase）。

## 精灵、颜色与碰撞类型/Sprite, Color, and Collider Type

在项目窗口（Project）选中瓦片资源（Tile Asset），可查看精灵（Sprite）、基础颜色（Color）和碰撞体类型（Collider Type）。碰撞体类型可设为无（None）、精灵轮廓（Sprite）或格子轮廓（Grid）。

## 从资源到格子/Using a Tile in a Cell

想把一份资源画到地图层，见 [[Codex output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting|瓦片调色板与绘制（Tile Palette and Painting）]]。以该资源设置生成物理形状的方法见 [[Codex output/Unity/18 瓦片地图碰撞 - Tilemap Collision|瓦片地图碰撞（Tilemap Collision）]]。需要查询某格用了哪份资源时，见 [[Codex output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#读取单格瓦片/GetTile|读取单格瓦片（GetTile）]]。

资料依据为 Unity 2021.3 的 Tile Asset 手册。
