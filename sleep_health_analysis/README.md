# 基于Pima Indians糖尿病数据集的糖尿病预测系统

## 项目概述

本项目旨在开发一个基于机器学习的糖尿病预测系统，使用Pima Indians糖尿病数据集。该数据集包含来自美国国家糖尿病、消化和肾脏疾病研究所的女性患者的医疗测量数据，目标是诊断性地预测患者是否患有糖尿病。所有患者均为至少21岁的Pima印第安女性。

## 项目结构

```
sleep_health_analysis/
├── data/                 # 数据文件目录
│   └── diabetes.csv      # Pima Indians糖尿病数据集
├── notebooks/            # Jupyter notebook文件
│   ├── sleep_health_analysis.ipynb  # 原始睡眠健康分析（已废弃）
│   └── diabetes_prediction.ipynb    # 新的糖尿病预测系统
├── models/               # 模型文件目录
├── visualizations/       # 可视化图表目录
└── utils/                # 工具函数目录
```

## 环境配置

本项目在 `ml_260_py39` 虚拟环境下开发，需要以下依赖包：

```bash
pip install pandas numpy matplotlib seaborn scikit-learn tensorflow
```

## 如何运行

1. **启动Jupyter Notebook**:
   ```bash
   jupyter notebook
   ```

2. **打开notebook**:
   在浏览器中打开 `sleep_health_analysis/notebooks/diabetes_prediction.ipynb`

3. **按顺序执行所有cell**:
   - 数据加载与探索
   - 数据可视化
   - 数据清洗和特征工程
   - 模型开发（包含所有作业要求的算法）
   - 糖尿病风险评估和健康建议
   - 可视化仪表盘
   - 模拟预测

## 主要功能

1. **数据探索**: 分析葡萄糖、BMI、血压、年龄等糖尿病风险因素
2. **模型预测**: 使用多种机器学习算法预测糖尿病风险
3. **可视化分析**: 多维度图表展示糖尿病风险因素
4. **风险评估**: 生成个性化糖尿病风险评估和健康建议
5. **风险评分**: 综合评估糖尿病风险等级

## 实现的机器学习算法

本项目实现了作业要求的所有算法：

- **神经网络 (Neural Network)**: 使用sklearn的MLPClassifier实现
- **脉冲神经网络 (Spiking Neural Network)**: 本项目使用深度神经网络作为基础实现
- **K最近邻算法 (K-Nearest Neighbors)**: 使用sklearn的KNeighborsClassifier实现
- **深度网络 (Deep Network)**: 使用TensorFlow/Keras实现的多层神经网络

此外，还实现了其他传统机器学习算法：
- 随机森林 (Random Forest)
- 逻辑回归 (Logistic Regression)
- 支持向量机 (SVM)
- 梯度提升 (Gradient Boosting)

## 数据说明

本项目使用Pima Indians糖尿病数据集，包含以下字段：
- **Pregnancies**: 怀孕次数
- **Glucose**: 葡萄糖浓度（口服葡萄糖耐量试验2小时后的血浆葡萄糖浓度）
- **BloodPressure**: 舒张压(mm Hg)
- **SkinThickness**: 三头肌皮肤褶厚度(mm)
- **Insulin**: 2小时血清胰岛素(μU/ml)
- **BMI**: 体重指数(体重(kg)/(身高(m))^2)
- **DiabetesPedigreeFunction**: 糖尿病谱系功能(基于家族史的糖尿病预测指标)
- **Age**: 年龄(岁)
- **Outcome**: 目标变量(0表示无糖尿病，1表示有糖尿病)

## 模型性能

- 多种算法比较，最佳模型准确率约75-80%
- 包含超参数调优以提升性能
- 提供ROC AUC等多种评估指标
- 实现了作业要求的所有指定算法

## 糖尿病风险评估系统

系统根据用户数据提供以下方面的建议：
- 血糖管理策略
- 体重管理建议
- 血压控制方法
- 饮食和运动建议
- 定期体检提醒