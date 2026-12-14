/* BookedUp store links. Leave a link empty ('') until that store approves the app:
   the website then shows "Coming soon" for it, and the card's QR code (paradoxdatasystems.com/get/)
   sends phones to the BookedUp page instead. Paste the real link in when the app is live, and
   everything (QR code, buttons) switches over by itself. No need to reprint cards. */
window.BOOKEDUP_STORES = {
  ios: '',      // App Store, e.g. 'https://apps.apple.com/us/app/bookedup-appointment-book/id0000000000'
  android: 'https://play.google.com/store/apps/details?id=com.paradoxdatasystems.bookedup'   // live on Google Play since Dec 13, 2026
};

/* Google Play listing made for each kind of business, reached by a link (Play Console > Store listings >
   custom listing with a "unique URL"). Fill in the name chosen there, e.g. barbers: 'barbers', and that
   business's page sends people to its own Play listing. Empty = the main listing. */
window.BOOKEDUP_PLAY_LISTINGS = {
  // barbers: 'barbers', 'hair-stylists': 'hair-stylists', ...
};
