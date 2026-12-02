import './globals.css';

export const metadata = {
  title: 'Happy Birthday Eva',
  description: 'A little yellow birthday adventure for Evanatasha.',
  icons: { icon: '/favicon.svg' },
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
