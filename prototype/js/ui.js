// Formatting shared by the six screens.
export function escapeHtml(value) {
  return String(value ?? '').replace(/[&<>"']/g, char => ({
    '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'
  })[char]);
}

const paths = {
  arrow: 'M4 12h16m-6-6 6 6-6 6',
  right: 'm9 6 6 6-6 6',
  down: 'm6 9 6 6 6-6',
  close: 'M6 6l12 12M18 6 6 18',
  menu: 'M3 7h18M3 12h18M3 17h18',
  contract: 'M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 12h8M8 16h5',
  folder: 'M3 5a1 1 0 0 1 1-1h5l2 3h9a1 1 0 0 1 1 1v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2zM3 10h18',
  calendar: 'M7 3v4M17 3v4M3 10h18M5 5h14q2 0 2 2v12q0 2-2 2H5q-2 0-2-2V7q0-2 2-2ZM7 14h1m3 0h1m3 0h1M7 17h1m3 0h1',
  money: 'M4 5h16q2 0 2 2v10q0 2-2 2H4q-2 0-2-2V7q0-2 2-2ZM15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0ZM5.5 12h.1m12.8 0h.1',
  shield: 'M12 2 3.5 5.5V11q0 7 8.5 11 8.5-4 8.5-11V5.5zM8.5 12l2.5 2.5 4.5-5',
  people: 'M15 20v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M12.5 7a4 4 0 1 1-8 0 4 4 0 0 1 8 0ZM17 3.5a4 4 0 0 1 0 7.5m1 3a5 5 0 0 1 4 5v1',
  layers: 'm2 7 10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',
  plus: 'M12 5v14M5 12h14',
  check: 'm4.5 12 5 5 10-11',
  sound: 'M3 10v4m4-8v12m5-15v18m5-14v10m4-7v4',
  clock: 'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0ZM12 6v6l4 2',
  cloud: 'M7 19h11a4.5 4.5 0 0 0 0-9 6.5 6.5 0 0 0-12.7-.5A4.8 4.8 0 0 0 7 19Z',
  overview: 'M3 3h7v7H3zm11 0h7v7h-7zM3 14h7v7H3zm11 0h7v7h-7z',
  search: 'M17 10A7 7 0 1 1 3 10a7 7 0 0 1 14 0Zm-2 5 6 6',
  pen: 'm15 6 3 3M4 20l4-1L21 6l-3-3L5 16zM12 20h9',
  refresh: 'M4 10a8 8 0 1 1 1.5 7M4 4v6h6',
  send: 'M3 5h18v14H3zM3 6l9 7 9-7',
  download: 'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
  vault: 'M3 5h18v5H3zm2 5v10h14V10m-9 4h4'
};

export function icon(name, size = 18) {
  return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="${paths[name]}"/></svg>`;
}

export function place(tender) {
  return tender.id === 'IB2500489210-00' ? 'Đồng Nai' : 'Cần Thơ';
}
