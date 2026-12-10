import pandera.pandas as pa 

GEOLOCATION_SCHEMA = pa.DataFrameSchema(

    columns={

        "geolocation_zip_code_prefix": pa.Column(
            int 
        ),

        "geolocation_lat": pa.Column(
            float
        ),

        "geolocation_lng": pa.Column(
            float
        ),

        "geolocation_city": pa.Column(
            str
        ),

        "geolocation_state": pa.Column(
            str
        )
    },
    # o contrato precisa conter apenas as colunas declaradas
    strict=True,

    # o contrato nao converte datatypes, o df deve seguir a estrutura declarada
    coerce=False
)

def validate_geolocation(df):

    validated_df = GEOLOCATION_SCHEMA.validate(
        df
    )

    return validated_df

