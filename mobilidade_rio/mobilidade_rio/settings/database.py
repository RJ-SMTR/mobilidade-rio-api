from os import getenv


def postgres_options(default_sslmode="require"):
    options = {
        "sslmode": getenv("DB_SSLMODE", default_sslmode),
    }

    sslrootcert = getenv("DB_SSLROOTCERT")
    if sslrootcert:
        options["sslrootcert"] = sslrootcert

    return options
