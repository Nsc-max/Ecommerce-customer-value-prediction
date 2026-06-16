# GitHub 上传说明

这个版本已经拆分为公开仓库版本和本地私有核心代码版本。

## 直接上传到 GitHub 的内容

请上传 `ecommerce-customer-value-prediction-public` 文件夹中的内容。

公开仓库中保留了：

- 项目说明 `README.md` / `README_CN.md`
- 工程化目录结构
- 数据读取、配置、训练入口、可视化代码
- 已生成的模型指标与图片结果
- 核心代码的公开 API wrapper

## 不要上传的内容

不要上传 `ecommerce-customer-value-prediction-private-local-only` 文件夹。

其中包含：

- `features_core.py`：核心特征工程逻辑
- `modeling_core.py`：核心建模与评价逻辑
- `online_retail_II.csv`：本地运行用原始数据

## 本地完整运行方法

如需在本地重新运行完整 pipeline：

1. 将私有包中的 `private_src/` 复制到公开项目根目录；
2. 将私有包中的 `data/raw/online_retail_II.csv` 复制到公开项目的 `data/raw/`；
3. 运行：

```bash
pip install -r requirements.txt
python run_pipeline.py
```

公开版本没有这些私有文件时，项目不会重新训练模型，这是有意设计的，目的是避免核心实现被公开。
