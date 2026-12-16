(() => {
  if (location.origin !== 'https://patrickodonnell.ie') return;
  if (new URLSearchParams(location.search).get('monitor') === 'dot') {
    // Keep monitoring separate even when following an internal page link.
    for (const link of document.links) {
      const url = new URL(link.href);
      if (url.origin === location.origin && (url.pathname === '/' || url.pathname.endsWith('.html'))) {
        url.searchParams.set('monitor','dot');
        link.href = url.href;
      }
    }
    return;
  }
  try {
    if (localStorage.getItem('pod.analytics.disabled') === '1') return;
  } catch { return; }
  const beacon = document.createElement('script');
  beacon.type = 'module';
  beacon.src = 'https://static.cloudflareinsights.com/beacon.min.js';
  beacon.setAttribute('data-cf-beacon', '{"token": "32f2c247e2ad40bfa21cbd0a32835f80"}');
  document.body.appendChild(beacon);
})();
