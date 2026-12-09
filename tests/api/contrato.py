# Lab 5.2 y desafío 6.2. Centraliza la validación de esquemas OpenAPI para
# respuestas reales y dobles de red. El validador resuelve los componentes
# referenciados y reporta los campos que incumplen el contrato.

"""Validación de respuestas contra los esquemas del contrato OpenAPI.

Uso en una prueba:
    from tests.api.contrato import validar
    validar(contrato, "ProductPage", res.json())

Si la respuesta no cumple el esquema, lanza jsonschema.ValidationError con el detalle.
"""
from jsonschema import Draft202012Validator


def validar(contrato: dict, esquema: str, datos) -> None:
    schema = {"$ref": f"#/components/schemas/{esquema}", "components": contrato["components"]}
    Draft202012Validator(schema).validate(datos)
