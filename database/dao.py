from database.DB_connect import DBConnect
from database.DB_connect import DBConnect
from model.filiale import Filiale
class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_filiali() -> dict[int, Filiale] | None:
        """
        Restituisce tutte le filiali presenti nel database in un dizionario {id: Filiale}.
        """
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """
                SELECT id, codice, nome, citta, provincia, latitudine, longitudine
                FROM filiale
            """
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(
                    id=row["id"],
                    codice=row["codice"],
                    nome=row["nome"],
                    citta=row["citta"],
                    provincia=row["provincia"],
                    latitudine=float(row["latitudine"]),
                    longitudine=float(row["longitudine"]),
                )
                result[filiale.id] = filiale
        except Exception as e:
            print(f"Errore durante la query get_filiali: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_collegamenti() -> list[dict] | None:
        """
        Restituisce i collegamenti bidirezionali tra filiali (escludendo i bonifici sulla stessa filiale)
        con somma totale degli importi e numero complessivo di bonifici.
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """
                SELECT
                    LEAST(id_filiale_origine, id_filiale_destinazione) AS id_f1,
                    GREATEST(id_filiale_origine, id_filiale_destinazione) AS id_f2,
                    SUM(importo) AS somma_importi,
                    COUNT(*) AS num_bonifici
                FROM bonifico
                WHERE id_filiale_origine IS NOT NULL
                  AND id_filiale_destinazione IS NOT NULL
                  AND id_filiale_origine <> id_filiale_destinazione
                GROUP BY id_f1, id_f2
            """
        try:
            cursor.execute(query)
            for row in cursor:
                result.append({
                    "id_f1": row["id_f1"],
                    "id_f2": row["id_f2"],
                    "somma_importi": float(row["somma_importi"]),
                    "num_bonifici": int(row["num_bonifici"]),
                })
        except Exception as e:
            print(f"Errore durante la query get_collegamenti: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result