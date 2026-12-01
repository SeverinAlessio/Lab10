from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    def get_all_filiali(self):
        conn = DBConnect.get_connection()
        if conn is None:
            raise ConnectionError("Impossibile connettersi al database.")

        cursor = conn.cursor()
        try:
            cursor.execute("""
                  SELECT id, codice, nome, citta, provincia, latitudine, longitudine
                  FROM filiale
                  ORDER BY id
              """)
            return [Filiale(*row) for row in cursor.fetchall()]
        finally:
            cursor.close()
            conn.close()

    def get_collegamenti(self):

        conn = DBConnect.get_connection()
        if conn is None:
            raise ConnectionError("Impossibile connettersi al database.")

        cursor = conn.cursor()
        try:
            cursor.execute("""
                  SELECT
                      LEAST(id_filiale_origine, id_filiale_destinazione) AS id1,
                      GREATEST(id_filiale_origine, id_filiale_destinazione) AS id2,
                      AVG(importo) AS importo_medio
                  FROM bonifico
                  WHERE id_filiale_origine <> id_filiale_destinazione
                  GROUP BY
                      LEAST(id_filiale_origine, id_filiale_destinazione),
                      GREATEST(id_filiale_origine, id_filiale_destinazione)
                  ORDER BY id1, id2
              """)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()