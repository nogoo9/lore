type TitledEntry = { id: string; data: { title?: string; name?: string } };

export const lookupTitle = (entries: readonly TitledEntry[], slug: string): string => {
  const match = entries.find((item) => item.id === slug);
  return match?.data.title ?? match?.data.name ?? slug.replaceAll('-', ' ');
};

export const lorePillClass = (category: string): string => {
  if (category === 'Place') return 'pill-moss';
  if (category === 'Artifact') return 'pill-gold';
  if (category === 'Realm') return 'pill-crimson';
  return '';
};
