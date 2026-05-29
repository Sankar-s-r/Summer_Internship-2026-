import matplotlib.pyplot as plt
import seaborn as sns



sns.displot([0, 1, 2, 3, 4, 5])

plt.show()


sns.displot([0, 1, 2, 3, 4, 5], kind="kde")

plt.show()


tips = sns.load_dataset("tips")
corr = tips.corr(numeric_only=True)

sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.show()

sns.histplot(tips["total_bill"], kde=True)
plt.show()

iris = sns.load_dataset("iris")
sns.pairplot(iris, hue="species")
plt.show()

