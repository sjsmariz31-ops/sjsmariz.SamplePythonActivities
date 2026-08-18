{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyPlLPnfI5nqtrB26z3Y0kUO",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/sjsmariz31-ops/sjsmariz.SamplePythonActivities/blob/main/Q1_NARRA_FA1_ARIZ_revised.ipynb\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 1,
      "metadata": {
        "id": "6H6pQ8ArPkT4",
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "outputId": "35399773-7fd7-43e2-a675-570aa7ed6aee"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Enter x1:2\n",
            "Enter y1:3\n",
            "Enter x2:7\n",
            "Enter y2:8\n",
            "Distance is 7.07\n"
          ]
        }
      ],
      "source": [
        "#Revised version of Formative Assessment 1\n",
        "import math\n",
        "# Ask for x1, y1, x2, and y2.\n",
        "x1= float(input(\"Enter x1:\"))\n",
        "y1= float(input(\"Enter y1:\"))\n",
        "x2= float(input(\"Enter x2:\"))\n",
        "y2= float(input(\"Enter y2:\"))\n",
        "\n",
        "# Calculate the distance between them.\n",
        "distance= math.sqrt(math.pow(x2 - x1 , 2 ) + math.pow(y2 -y1 , 2))\n",
        "\n",
        "# Print final distance.\n",
        "print(\"Distance is\", round(distance, 2 ))\n",
        "\n",
        "#1. The math libraries made programming easier, faster, and more accurate by providing built in functions basic math, advanced calculations, or even statistics.\n",
        "\n",
        "#2. With the sqrt() it becaame more aesier to square number and formulas.\n",
        "\n",
        "#3. Without it, it will be much more harder to create formulasa from scratch, like we would need to write many steps and formulas just to get the answer, which can be hard for beginners."
      ]
    }
  ]
}
