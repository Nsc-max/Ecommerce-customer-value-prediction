    # 电商用户消费金额预测

    本项目基于电商交易明细数据，预测每位用户在未来 30 天内的消费金额。项目已从原来的探索性 notebook 重构为更适合上传 GitHub 的机器学习工程结构，包括模块化代码、统一运行入口、模型评价结果和优化后的可视化图表。

    > 注意：本版本将一部分核心实现作为未公开内容处理。公开仓库主要用于作品集展示；如需本地完整运行，请将私有目录 `private_src/` 和原始数据复制到项目根目录。详情见 `docs/private_code_policy.md`。

    ## 项目亮点

    - 对真实交易数据进行清洗，包括重复值、缺失用户 ID、取消订单、异常数量和异常价格。
    - 将交易级数据聚合为用户级特征，包括 RFM、价格偏好、购买时间偏好和用户分群等。
    - 使用 Dummy Mean、Ridge Regression、Random Forest Regression 预测未来 30 天用户消费金额。
    - 将最终可视化结果保存为 GitHub 可展示的图片。
    - 将部分核心特征工程与建模代码放入本地私有目录，避免全部实现公开。

    ## 项目结构

    ```text
    .
    ├── data/
    │   ├── raw/                 # 原始数据，本地保存，不上传 GitHub
    │   └── processed/           # 生成结果，本地保存
    ├── docs/
    │   └── private_code_policy.md
    ├── notebooks/
    │   └── README.md
    ├── reports/
    │   ├── figures/
    │   └── metrics.json
    ├── src/
    │   └── ecommerce_clv/
    │       ├── config.py
    │       ├── data_loader.py
    │       ├── features.py          # 公开 wrapper，核心逻辑在私有目录
    │       ├── modeling.py          # 公开 wrapper，核心逻辑在私有目录
    │       ├── train.py
    │       └── visualization.py
    ├── run_pipeline.py
    ├── requirements.txt
    ├── pyproject.toml
    └── README.md
    ```

    ## 公开与私有拆分

    公开 GitHub 仓库中保留项目说明、工程结构、可视化代码和已生成结果。以下内容不建议上传：

    ```text
    private_src/ecommerce_clv_private/features_core.py
    private_src/ecommerce_clv_private/modeling_core.py
    data/raw/online_retail_II.csv
    ```

    这样既可以展示项目完整思路和结果，又可以避免把全部核心实现公开。

    ## 方法概要

    1. **数据清洗**：去重、删除缺失用户 ID、删除取消订单、删除无效数量和无效价格。
    2. **特征工程**：将交易明细转为用户级特征，包括购买频率、历史消费金额、购买间隔、价格偏好和用户分群等。
    3. **目标变量**：预测未来 30 天用户消费总金额。
    4. **模型训练**：比较基准模型、线性模型和树模型。
    5. **可视化输出**：生成模型对比、预测效果、误差分布、用户分群和特征重要性图。

    ## 当前结果

    | Model | MAE | RMSE | R² |
    |---|---:|---:|---:|
    | Ridge | 243.25 | 752.02 | 0.824 |
| Random Forest | 280.05 | 1446.50 | 0.349 |
| Dummy Mean | 361.54 | 1793.12 | -0.000 |

    ## 可视化结果

    ### 模型对比

    ![Model comparison](reports/figures/model_comparison.png)

    ### 真实值与预测值

    ![Actual vs predicted](reports/figures/actual_vs_predicted.png)

    ### 误差分布

    ![Residual distribution](reports/figures/residual_distribution.png)

    ### 用户分群

    ![Customer segments](reports/figures/customer_segments.png)

    ### 特征重要性

    ![Feature importance](reports/figures/feature_importance.png)

    ## 本地完整运行

    ```bash
    python -m venv .venv
    source .venv/bin/activate  # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python run_pipeline.py
    ```

    运行前需要将私有包中的 `private_src/` 和 `data/raw/online_retail_II.csv` 复制到公开项目根目录。没有这些文件时，项目会主动停止，这是为了避免核心代码被公开。

    ## 相比原始版本的改进

    - 将 notebook 风格代码重构为模块化 Python 工程。
    - 增加 `run_pipeline.py` 作为统一运行入口。
    - 修复取消订单判断、重复值处理、字段命名和模型评价变量复用等问题。
    - 将最终图表保存为适合 GitHub 展示的图片。
    - 增加 `.gitignore`，避免误传私有核心代码和本地数据文件。
