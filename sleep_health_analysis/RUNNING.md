# 糖尿病预测系统 - 运行说明

## 如何运行项目

### 1. 启动Jupyter Notebook

```bash
cd sleep_health_analysis
jupyter notebook
```

### 2. 打开并运行Notebook

在浏览器中打开以下文件：
```
notebooks/diabetes_prediction.ipynb
```

### 3. 按单元格顺序执行

按顺序执行notebook中的所有单元格：
1. 库导入（包含中文字体设置）
2. 数据加载与探索
3. 数据可视化（支持中文显示）
4. 数据清洗和特征工程
5. 模型开发（包含所有作业要求的算法）
6. 糖尿病风险评估
7. 可视化仪表盘
8. 模拟预测

## 项目功能验证

运行以下Python脚本验证项目是否正常：

```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, roc_auc_score
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import matplotlib
import warnings
warnings.filterwarnings('ignore')

# 设置中文字体支持
matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
matplotlib.rcParams['axes.unicode_minus'] = False

# 加载数据
df = pd.read_csv('data/diabetes.csv')

# 数据预处理
zero_columns = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
df_processed = df.copy()

for col in zero_columns:
    median_val = df_processed[df_processed[col] != 0][col].median()
    df_processed.loc[df_processed[col] == 0, col] = median_val

# 准备特征和目标变量
X = df_processed.drop('Outcome', axis=1)
y = df_processed['Outcome']

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 标准化特征
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 测试所有模型（包括作业要求的算法）
models = {
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10),
    'Logistic Regression': LogisticRegression(random_state=42, max_iter=1000),
    'SVM': SVC(random_state=42, probability=True),
    'Neural Network (MLP)': MLPClassifier(hidden_layer_sizes=(100, 50), random_state=42, max_iter=500),
    'K-Nearest Neighbors': KNeighborsClassifier(n_neighbors=5)
}

for name, model in models.items():
    if name in ['Logistic Regression', 'SVM', 'Neural Network (MLP)', 'K-Nearest Neighbors']:
        model.fit(X_train_scaled, y_train)
        y_pred = model.predict(X_test_scaled)
        y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]
    else:
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        y_pred_proba = model.predict_proba(X_test)[:, 1]
    
    accuracy = accuracy_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_pred_proba)
    
    print(f'{name}: 准确率={accuracy:.4f}, ROC AUC={roc_auc:.4f}')

print('项目验证成功！')
```

## 主要输出

- 训练好的多种机器学习模型 (保存在models/目录)
- 支持中文显示的数据可视化图表
- 个性化健康建议
- 糖尿病风险评估报告
- 包含作业要求的所有算法（神经网络、K最近邻、深度网络等）