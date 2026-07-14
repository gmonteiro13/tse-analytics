
import http
import argparse
import requests
from tqdm import tqdm
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "data"

class DownloadTSE:
    def __init__(self, data_path: Path | str = DATA_PATH):
        self.data_path = Path(data_path)

    def _download_file(self, url: str, filename: str, ano: int):
        year_path = self.data_path / str(ano)
        year_path.mkdir(parents=True, exist_ok=True)

        response = requests.get(url)
        if response.status_code == http.HTTPStatus.OK:
            file_path = year_path / filename
            file_path.write_bytes(response.content)
            print(f"Download do arquivo {filename} concluído com sucesso em {file_path}.")
        else:
            print(f"Falha ao baixar o arquivo {filename}. Status code: {response.status_code}")

    def download_candidatura(self, ano: int):
        url = f"https://cdn.tse.jus.br/estatistica/sead/odsele/consulta_cand/consulta_cand_{ano}.zip"
        self._download_file(url, f"consulta_cand_{ano}.zip", ano)
    
    def download_bens_candidatos(self, ano: int):
        url = f"https://cdn.tse.jus.br/estatistica/sead/odsele/bem_candidato/bem_candidato_{ano}.zip"
        self._download_file(url, f"bem_candidato_{ano}.zip", ano)
    
    def download_coligacoes(self, ano: int):
        url = f"https://cdn.tse.jus.br/estatistica/sead/odsele/consulta_coligacao/consulta_coligacao_{ano}.zip"
        self._download_file(url, f"consulta_coligacao_{ano}.zip", ano)
    
    def download_motivo_cassacao(self, ano: int):
        url = f"https://cdn.tse.jus.br/estatistica/sead/odsele/motivo_cassacao/motivo_cassacao_{ano}.zip"
        self._download_file(url, f"motivo_cassacao_{ano}.zip", ano)
    
    def download_votacao_municipio_zona(self, ano: int):
        url = f"https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_{ano}.zip"
        self._download_file(url, f"votacao_municipio_zona_{ano}.zip", ano)

    def download_all_years(self, start_year: int = 2000, end_year: int = 2025):
        election_years = range(start_year, end_year + 1, 2)
        download_methods = [
            self.download_candidatura,
            self.download_bens_candidatos,
            self.download_coligacoes,
            self.download_motivo_cassacao,
            self.download_votacao_municipio_zona,
        ]

        total_downloads = len(election_years) * len(download_methods)
        with tqdm(total=total_downloads, desc="Baixando arquivos", unit="arquivo") as progress_bar:
            for ano in election_years:
                for download_method in download_methods:
                    download_method(ano)
                    progress_bar.update(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download de arquivos do TSE")
    parser.add_argument("--start-year", '-s', type=int, default=2000, help="Ano inicial para download (padrão: 2000)")
    parser.add_argument("--end-year", '-e', type=int, default=2025, help="Ano final para download (padrão: 2025)")
    args = parser.parse_args()

    downloader = DownloadTSE()
    downloader.download_all_years(start_year=args.start_year, end_year=args.end_year)