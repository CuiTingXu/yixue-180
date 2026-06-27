# 从notebook中提取的可视化代码
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, roc_auc_score, roc_curve
import warnings
warnings.filterwarnings('ignore')

# 加载数据
df = pd.read_csv('./data/diabetes.csv')

# 处理零值（用中位数替换）
df_processed = df.copy()
zero_columns = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']

for col in zero_columns:
    median_val = df_processed[df_processed[col] != 0][col].median()
    df_processed.loc[df_processed[col] == 0, col] = median_val

# 准备特征和目标变量
feature_columns = [col for col in df_processed.columns if col not in ['Outcome', 'BMI_Category', 'Age_Group', 'Glucose_Level']]
X = df_processed[feature_columns]
y = df_processed['Outcome']

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 标准化特征
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 定义多个模型进行比较
models = {
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10),
    'Gradient Boosting': GradientBoostingClassifier(random_state=42, max_depth=5),
    'Logistic Regression': LogisticRegression(random_state=42, max_iter=1000),
    'SVM': SVC(random_state=42, probability=True)
}

# 训练和评估模型
model_results = {}

for name, model in models.items():
    if name in ['Logistic Regression', 'SVM']:
        # 对于这些模型使用标准化数据
        model.fit(X_train_scaled, y_train)
        y_pred = model.predict(X_test_scaled)
        y_pred_proba = model.predict_proba(X_test_scaled)[:, 1] if hasattr(model, 'predict_proba') else None
    else:
        # 对于树模型使用原始数据
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        y_pred_proba = model.predict_proba(X_test)[:, 1] if hasattr(model, 'predict_proba') else None
    
    accuracy = accuracy_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_pred_proba) if y_pred_proba is not None else 0
    
    # 计算交叉验证分数
    if name in ['Logistic Regression', 'SVM']:
        cv_scores = cross_val_score(model, X_train_scaled, y_train, cv=5, scoring='accuracy')
    else:
        cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='accuracy')
    
    model_results[name] = {
        'model': model,
        'accuracy': accuracy,
        'roc_auc': roc_auc,
        'cv_mean': cv_scores.mean(),
        'cv_std': cv_scores.std(),
        'predictions': y_pred,
        'probabilities': y_pred_proba
    }

# 选择最佳模型（基于准确率）
best_model_name = max(model_results, key=lambda x: model_results[x]['accuracy'])
best_model = model_results[best_model_name]['model']
best_predictions = model_results[best_model_name]['predictions']
best_probabilities = model_results[best_model_name]['probabilities']

# 创建visualizations目录
import os
if not os.path.exists('./visualizations'):
    os.makedirs('./visualizations')

# 1. 患者分布图
plt.style.use('default')
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# 目标变量分布
axes[0, 0].pie(df['Outcome'].value_counts(), labels=['No Diabetes', 'Diabetes'], autopct='%1.1f%%', startangle=90)
axes[0, 0].set_title('Diabetes Distribution')

# 年龄分布
axes[0, 1].hist(df['Age'], bins=20, color='skyblue', edgecolor='black')
axes[0, 1].set_title('Age Distribution')
axes[0, 1].set_xlabel('Age')
axes[0, 1].set_ylabel('Frequency')

# BMI分布
axes[1, 0].hist(df['BMI'], bins=20, color='lightgreen', edgecolor='black')
axes[1, 0].set_title('BMI Distribution')
axes[1, 0].set_xlabel('BMI')
axes[1, 0].set_ylabel('Frequency')

# 葡萄糖分布
axes[1, 1].hist(df['Glucose'], bins=20, color='salmon', edgecolor='black')
axes[1, 1].set_title('Glucose Concentration Distribution')
axes[1, 1].set_xlabel('Glucose Concentration')
axes[1, 1].set_ylabel('Frequency')

plt.tight_layout()
plt.savefig('./visualizations/diabetes_distribution.png', dpi=300, bbox_inches='tight')
plt.show()

# 2. ROC曲线比较
plt.figure(figsize=(10, 8))

for name, result in model_results.items():
    if result['probabilities'] is not None:
        fpr, tpr, _ = roc_curve(y_test, result['probabilities'])
        auc_score = result['roc_auc']
        plt.plot(fpr, tpr, label=f'{name} (AUC = {auc_score:.3f})')

plt.plot([0, 1], [0, 1], 'k--', label='Random Classifier')
plt.xlabel('False Positive Rate (FPR)')
plt.ylabel('True Positive Rate (TPR)')
plt.title('ROC Curve Comparison')
plt.legend()
plt.grid(True)
plt.savefig('./visualizations/roc_curves.png', dpi=300, bbox_inches='tight')
plt.show()

# 3. 模型性能比较
model_names = list(model_results.keys())
accuracies = [model_results[name]['accuracy'] for name in model_names]
auc_scores = [model_results[name]['roc_auc'] for name in model_names]

fig, ax = plt.subplots(figsize=(10, 6))
x = np.arange(len(model_names))
width = 0.35

ax.bar(x - width/2, accuracies, width, label='Accuracy', alpha=0.8)
ax.bar(x + width/2, auc_scores, width, label='ROC AUC', alpha=0.8)

ax.set_xlabel('Models')
ax.set_ylabel('Score')
ax.set_title('Model Performance Comparison')
ax.set_xticks(x)
ax.set_xticklabels(model_names, rotation=45)
ax.legend()

plt.tight_layout()
plt.savefig('./visualizations/model_performance_comparison.png', dpi=300, bbox_inches='tight')
plt.show()

# 4. 特征重要性
if best_model_name in ['Random Forest', 'Gradient Boosting']:
    if hasattr(best_model, 'feature_importances_'):
        feature_importance = pd.DataFrame({
            'feature': X.columns,
            'importance': best_model.feature_importances_
        }).sort_values('importance', ascending=False)

        # 可视化特征重要性
        plt.figure(figsize=(10, 8))
        sns.barplot(data=feature_importance, y='feature', x='importance')
        plt.title(f'{best_model_name} - Feature Importance')
        plt.xlabel('Importance')
        plt.savefig('./visualizations/feature_importance.png', dpi=300, bbox_inches='tight')
        plt.show()
elif best_model_name in ['Logistic Regression', 'SVM']:
    # 对于线性模型，使用系数绝对值作为特征重要性
    if hasattr(best_model, 'coef_'):
        # 对于二分类问题
        coef_importance = np.abs(best_model.coef_[0])
        feature_importance = pd.DataFrame({
            'feature': X.columns,
            'importance': coef_importance
        }).sort_values('importance', ascending=False)

        # 可视化特征重要性
        plt.figure(figsize=(10, 8))
        sns.barplot(data=feature_importance, y='feature', x='importance')
        plt.title(f'{best_model_name} - Feature Importance (|Coefficient|)')
        plt.xlabel('Importance (|Coefficient|)')
        plt.savefig('./visualizations/feature_importance.png', dpi=300, bbox_inches='tight')
        plt.show()

# 5. 特征比较
fig, axes = plt.subplots(2, 4, figsize=(20, 10))

features = ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age']

for i, feature in enumerate(features):
    row = i // 4
    col = i % 4
    
    df.boxplot(column=feature, by='Outcome', ax=axes[row, col])
    axes[row, col].set_title(f'{feature} vs Diabetes Status')
    axes[row, col].set_xlabel('Diabetes Status (0=No, 1=Yes)')

plt.tight_layout()
plt.savefig('./visualizations/diabetes_features_comparison.png', dpi=300, bbox_inches='tight')
plt.show()

# 6. 相关性热图
plt.figure(figsize=(10, 8))
correlation_matrix = df.corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, 
            square=True, fmt='.2f', cbar_kws={'shrink': 0.8})
plt.title('Feature Correlation Heatmap')
plt.tight_layout()
plt.savefig('./visualizations/correlation_heatmap.png', dpi=300, bbox_inches='tight')
plt.show()

# 7. 年龄BMI糖尿病率热图
# 创建年龄组和BMI类别
df_processed['Age_Group'] = pd.cut(df_processed['Age'], bins=[0, 30, 45, 60, 100], labels=['Young', 'Middle_Young', 'Middle_Old', 'Senior'])
df_processed['BMI_Category'] = pd.cut(df_processed['BMI'], bins=[0, 18.5, 25, 30, 100], labels=['Underweight', 'Normal', 'Overweight', 'Obese'])

# 计算各年龄组和BMI类别的糖尿病率
diabetes_rate = df_processed.groupby(['Age_Group', 'BMI_Category'])['Outcome'].mean().unstack()

plt.figure(figsize=(10, 8))
sns.heatmap(diabetes_rate, annot=True, cmap='Reds', fmt='.2f', cbar_kws={'shrink': 0.8})
plt.title('Diabetes Rate Heatmap by Age Group and BMI Category')
plt.ylabel('Age Group')
plt.xlabel('BMI Category')
plt.tight_layout()
plt.savefig('./visualizations/age_bmi_diabetes_heatmap.png', dpi=300, bbox_inches='tight')
plt.show()

# 8. 混淆矩阵
plt.figure(figsize=(8, 6))
cm = confusion_matrix(y_test, best_predictions)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.title(f'{best_model_name} Confusion Matrix')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.savefig('./visualizations/confusion_matrix.png', dpi=300, bbox_inches='tight')
plt.show()

# 9. 综合分析仪表板
fig = plt.figure(figsize=(20, 15))

# 1. 糖尿病患者分布
plt.subplot(3, 4, 1)
df['Outcome'].value_counts().plot(kind='pie', autopct='%1.1f%%', labels=['No Diabetes', 'Diabetes'])
plt.title('Diabetes Distribution')

# 2. 年龄与糖尿病关系
plt.subplot(3, 4, 2)
df.boxplot(column='Age', by='Outcome', ax=plt.gca())
plt.title('Age vs Diabetes Status')
plt.suptitle('')  # 移除自动生成的标题

# 3. BMI与糖尿病关系
plt.subplot(3, 4, 3)
df.boxplot(column='BMI', by='Outcome', ax=plt.gca())
plt.title('BMI vs Diabetes Status')
plt.suptitle('')

# 4. 葡萄糖与糖尿病关系
plt.subplot(3, 4, 4)
df.boxplot(column='Glucose', by='Outcome', ax=plt.gca())
plt.title('Glucose vs Diabetes Status')
plt.suptitle('')

# 5. 血压与糖尿病关系
plt.subplot(3, 4, 5)
df.boxplot(column='BloodPressure', by='Outcome', ax=plt.gca())
plt.title('Blood Pressure vs Diabetes Status')
plt.suptitle('')

# 6. 胰岛素与糖尿病关系
plt.subplot(3, 4, 6)
df.boxplot(column='Insulin', by='Outcome', ax=plt.gca())
plt.title('Insulin vs Diabetes Status')
plt.suptitle('')

# 7. 怀孕次数与糖尿病关系
plt.subplot(3, 4, 7)
df.boxplot(column='Pregnancies', by='Outcome', ax=plt.gca())
plt.title('Pregnancies vs Diabetes Status')
plt.suptitle('')

# 8. 糖尿病谱系函数与糖尿病关系
plt.subplot(3, 4, 8)
df.boxplot(column='DiabetesPedigreeFunction', by='Outcome', ax=plt.gca())
plt.title('Diabetes Pedigree Function vs Diabetes Status')
plt.suptitle('')

# 9. 皮肤厚度与糖尿病关系
plt.subplot(3, 4, 9)
df.boxplot(column='SkinThickness', by='Outcome', ax=plt.gca())
plt.title('Skin Thickness vs Diabetes Status')
plt.suptitle('')

# 10. 模型性能对比
plt.subplot(3, 4, 10)
model_names = list(model_results.keys())
accuracies = [model_results[name]['accuracy'] for name in model_names]
plt.bar(model_names, accuracies)
plt.title('Model Accuracy Comparison')
plt.ylabel('Accuracy')
plt.xticks(rotation=45)

# 11. ROC AUC对比
plt.subplot(3, 4, 11)
auc_scores = [model_results[name]['roc_auc'] for name in model_names]
plt.bar(model_names, auc_scores)
plt.title('Model ROC AUC Comparison')
plt.ylabel('ROC AUC')
plt.xticks(rotation=45)

# 12. 特征重要性（最佳模型）
plt.subplot(3, 4, 12)
if best_model_name in ['Random Forest', 'Gradient Boosting']:
    if hasattr(best_model, 'feature_importances_'):
        top_features = feature_importance.head(6)
        plt.barh(top_features['feature'], top_features['importance'])
        plt.title(f'{best_model_name} Feature Importance')
else:
    top_features = feature_importance.head(6)
    plt.barh(top_features['feature'], top_features['importance'])
    plt.title(f'{best_model_name} Feature Importance')

plt.tight_layout()
plt.savefig('./visualizations/comprehensive_dashboard.png', dpi=300, bbox_inches='tight')
plt.show()

print("所有图表已保存到visualizations目录中")