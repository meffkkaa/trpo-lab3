from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Any

app = FastAPI(title="ТРПО Лабораторная работа №3 — Вариант 21")

class MatrixRequest(BaseModel):
    matrix: list[list[Any]]

@app.post("/api/v1/matrix/border-sum")
def calculate_border_sum(request: MatrixRequest):
    matrix = request.matrix

    if not matrix:
        raise HTTPException(
            status_code=400,
            detail="Матрица не может быть пустой"
        )

    n = len(matrix)

    for i in range(n):
        if len(matrix[i]) != n:
            raise HTTPException(
                status_code=400,
                detail="Матрица должна быть квадратной (число строк равно числу столбцов)"
            )

        for j in range(n):
            val = matrix[i][j]
            if isinstance(val, bool) or not isinstance(val, (int, float)):
                raise HTTPException(
                    status_code=400,
                    detail=f"Элемент [{i}][{j}] должен быть числом"
                )

    total_sum = 0
    border_elements = []

    for i in range(n):
        for j in range(n):
            if i == 0 or i == n - 1 or j == 0 or j == n - 1:
                total_sum += matrix[i][j]
                border_elements.append(matrix[i][j])

    print("Получена матрица:", matrix)
    print("Сумма крайних элементов:", total_sum)

    return {
        "data": {
            "size": f"{n}x{n}",
            "borderElements": border_elements,
            "sum": total_sum
        }
    }
