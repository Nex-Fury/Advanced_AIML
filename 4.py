import os
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
from sklearn.datasets import load_iris
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier


class IrisKNNPortfolioClassifier:
    """An enterprise-grade wrapper class for implementing, evaluating,

    and visualizing K-Nearest Neighbors on the Iris Dataset.
    """

    def __init__(self, n_neighbors: int = 3, test_size: float = 0.3, random_state: int = 42):
        self.n_neighbors = n_neighbors
        self.test_size = test_size
        self.random_state = random_state

        # Initialize placeholders
        self.clf = KNeighborsClassifier(n_neighbors=self.n_neighbors)
        self.iris = load_iris()
        self.X = self.iris.data
        self.y = self.iris.target
        self.target_names = self.iris.target_names

        # Use Petal dimensions (indices 2 & 3) for optimized 2D visualization
        self.X_visual = self.X[:, [2, 3]]

    def process_and_train(self) -> None:
        """Splits data and trains the KNN classifier."""
        # Split full dataset for metrics
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            self.X, self.y, test_size=self.test_size, random_state=self.random_state
        )

        # Split 2D visualization data
        (
            self.X_train_vis,
            self.X_test_vis,
            self.y_train_vis,
            self.y_test_vis,
        ) = train_test_split(
            self.X_visual,
            self.y,
            test_size=self.test_size,
            random_state=self.random_state,
        )

        # Train models
        self.clf.fit(self.X_train, self.y_train)

        self.clf_vis = KNeighborsClassifier(n_neighbors=self.n_neighbors)
        self.clf_vis.fit(self.X_train_vis, self.y_train_vis)

    def generate_metrics_report(self) -> None:
        """Prints an advanced evaluation report to the console."""
        predictions = self.clf.predict(self.X_test)

        print("\n" + "=" * 65)
        print(f" PRODUCTION MODEL PERFORMANCE REPORT (K={self.n_neighbors}) ")
        print("=" * 65)

        print("\n[INFO] Confusion Matrix:")
        print(confusion_matrix(self.y_test, predictions))

        print("\n[INFO] Classification Performance Metrics:")
        print(classification_report(self.y_test, predictions, target_names=self.target_names))

        print("\n[INFO] Itemised Sample Audit Log:")
        for idx, (actual, pred) in enumerate(zip(self.y_test, predictions)):
            status = "SUCCESS" if actual == pred else "MISCLASSIFIED ❌"
            print(
                f"Sample ID: {idx+1:02d} | Actual: {self.target_names[actual]:10s} -> Predicted: {self.target_names[pred]:10s} | Status: {status}"
            )

    def plot_advanced_boundaries(self, output_filename: str = "knn_decision_boundaries.png") -> None:
        """Generates and saves a publication-quality visualization displaying

        decision boundaries, actual species, and prediction errors.
        """
        predictions_vis = self.clf_vis.predict(self.X_test_vis)
        correct_mask = predictions_vis == self.y_test_vis
        wrong_mask = predictions_vis != self.y_test_vis

        # Setup meshgrid for boundary painting
        h = 0.02
        x_min, x_max = self.X_visual[:, 0].min() - 0.5, self.X_visual[:, 0].max() + 0.5
        y_min, y_max = self.X_visual[:, 1].min() - 0.5, self.X_visual[:, 1].max() + 0.5
        xx, yy = np.meshgrid(np.arange(x_min, x_max, h), np.arange(y_min, y_max, h))

        # Predict boundaries
        Z = self.clf_vis.predict(np.c_[xx.ravel(), yy.ravel()])
        Z = Z.reshape(xx.shape)

        # Custom high-contrast professional color palettes
        cmap_light = ListedColormap(["#E6F2FF", "#FFF2E6", "#EBF7EB"])
        species_styles = {
            0: {"color": "#1f77b4", "marker": "o", "label": "Setosa"},
            1: {"color": "#ff7f0e", "marker": "s", "label": "Versicolor"},
            2: {"color": "#2ca02c", "marker": "^", "label": "Virginica"},
        }

        fig, ax = plt.subplots(figsize=(12, 8), dpi=150)

        # Plot background decision regions
        ax.pcolormesh(xx, yy, Z, cmap=cmap_light, shading="auto")

        # Overlay species data points with outcome status rings
        for species_id, style in species_styles.items():
            species_mask = self.y_test_vis == species_id

            # Correct Classifications (Green Ring)
            c_combo = species_mask & correct_mask
            if np.any(c_combo):
                ax.scatter(
                    self.X_test_vis[c_combo, 0],
                    self.X_test_vis[c_combo, 1],
                    color=style["color"],
                    marker=style["marker"],
                    edgecolor="#228B22",
                    linewidth=1.5,
                    s=130,
                    label=f"{style['label']} (Correct)",
                    zorder=3,
                )

            # Incorrect Classifications (Red Ring)
            w_combo = species_mask & wrong_mask
            if np.any(w_combo):
                ax.scatter(
                    self.X_test_vis[w_combo, 0],
                    self.X_test_vis[w_combo, 1],
                    color=style["color"],
                    marker=style["marker"],
                    edgecolor="#DC143C",
                    linewidth=3.0,
                    s=200,
                    label=f"{style['label']} (Misclassified)",
                    zorder=4,
                )

        # Polish aesthetics
        ax.set_title(
            f"KNN Feature Space Decision Boundaries (K={self.n_neighbors})\nOuter Halo Indicates Prediction Accuracy Status",
            fontsize=14,
            pad=15,
            fontweight="bold",
        )
        ax.set_xlabel("Petal Length (cm)", fontsize=11, labelpad=8)
        ax.set_ylabel("Petal Width (cm)", fontsize=11, labelpad=8)
        ax.legend(loc="upper left", framealpha=0.9, facecolor="white", edgecolor="none")
        ax.grid(True, linestyle=":", alpha=0.6)

        # Clean canvas layouts and save to file
        plt.tight_layout()
        plt.savefig(output_filename)
        print(f"\n[SUCCESS] Advanced visualization saved as: '{output_filename}'")
        plt.show()


if __name__ == "__main__":
    # Execute the portfolio engine pipeline
    engine = IrisKNNPortfolioClassifier(n_neighbors=3)
    engine.process_and_train()
    engine.generate_metrics_report()
    engine.plot_advanced_boundaries()
