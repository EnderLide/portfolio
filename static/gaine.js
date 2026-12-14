// Les deux dimensions sont en mètres. Je calcule la section une seule fois.
const section = 0.500 * 0.250;
const curseur = document.querySelector('#debit');
const volume = document.querySelector('#volume');
const vitesse = document.querySelector('#vitesse');

function afficherVitesse() {
  // Je passe de m³/h à m³/s avant de diviser par la section en m².
  const debit = curseur.valueAsNumber;
  const metresParSeconde = debit / 3600 / section;
  volume.value = debit.toLocaleString('fr-FR') + ' m³/h';
  vitesse.value = metresParSeconde.toLocaleString('fr-FR', {minimumFractionDigits: 1}) + ' m/s';
  curseur.setAttribute('aria-valuetext', volume.value);
}

// Je mets aussi à jour le résultat si le navigateur a restauré la position du curseur.
curseur.addEventListener('input', afficherVitesse);
afficherVitesse();
