"""
Module de génération de codes QR à partir d'URLs.
"""

import qrcode
from urllib.parse import urlparse
from pathlib import Path
from typing import Optional


def validate_url(url: str) -> bool:
    """
    Valide qu'une chaîne est une URL valide.
    
    Args:
        url: La chaîne à valider
        
    Returns:
        True si l'URL est valide, False sinon
    """
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except Exception:
        return False


def generate_qr_code(
    url: str,
    output_path: str,
    size: int = 10,
    border: int = 4
) -> bool:
    """
    Génère un code QR à partir d'une URL et le sauvegarde en PNG.
    
    Args:
        url: Le lien à encoder dans le QR code
        output_path: Chemin de sortie du fichier PNG
        size: Taille du QR code (par défaut 10)
        border: Taille de la bordure (par défaut 4)
        
    Returns:
        True si la génération a réussi, False sinon
        
    Raises:
        ValueError: Si l'URL est invalide ou le chemin de sortie invalide
    """
    # Validation de l'URL
    if not validate_url(url):
        raise ValueError(f"URL invalide: {url}")
    
    # Validation du chemin de sortie
    output = Path(output_path)
    if not output.parent.exists():
        try:
            output.parent.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            raise ValueError(f"Impossible de créer le répertoire de sortie: {e}")
    
    # Validation des paramètres
    if size < 1:
        raise ValueError("La taille doit être supérieure à 0")
    if border < 0:
        raise ValueError("La bordure doit être positive ou nulle")
    
    try:
        # Configuration du QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=size,
            border=border,
        )
        
        # Ajout des données
        qr.add_data(url)
        qr.make(fit=True)
        
        # Création de l'image
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Sauvegarde
        img.save(output_path)
        
        return True
        
    except Exception as e:
        raise RuntimeError(f"Erreur lors de la génération du QR code: {e}")
