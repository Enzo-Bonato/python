import qrcode
from pathlib import Path

data = 'digitaltelecom.net.br'
img =  qrcode.make(data)

out_dir = Path.home() / "Imagens"
out_dir.mkdir(parents=True, exist_ok=True)

out_path = out_dir / "digital.png"
img.save(out_path)

print(f'Salvo em: {out_path}.')