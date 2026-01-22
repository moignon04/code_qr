"""
Point d'entrée pour tester la génération de codes QR.
"""

from qr_generator import generate_qr_code
import sys


def main():
    """Exemple d'utilisation du générateur de QR codes."""
    
    # Exemple avec une URL de test
    test_url = "https://forms.gle/BsV2h4sCRwzq43M6A"
    output_file = "test_qr_code.png"
    
    print(f"Génération d'un QR code pour: {test_url}")
    print(f"Fichier de sortie: {output_file}")
    
    try:
        success = generate_qr_code(
            url=test_url,
            output_path=output_file,
            size=10,
            border=4
        )
        
        if success:
            print(f"✓ QR code généré avec succès: {output_file}")
        else:
            print("✗ Échec de la génération du QR code")
            sys.exit(1)
            
    except ValueError as e:
        print(f"✗ Erreur de validation: {e}")
        sys.exit(1)
    except RuntimeError as e:
        print(f"✗ Erreur lors de la génération: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"✗ Erreur inattendue: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
