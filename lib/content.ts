import "server-only";
import { cache } from "react";
import { readJson } from "./storage";

export type ShowroomImage = {
  src: string;
  alt: string;
  caption?: string;
  fit?: "cover" | "contain";
  imgClass?: string;
  captionOverlay?: boolean;
};
/** `focus` is an object-position class, for slides whose subject is off-centre. */
export type HeroSlide = { img: string; title: string; sub: string; focus?: string };
export type Review = { name: string; when: string; text: string; color: string };
export type InstagramPost = { image: string; caption: string; href: string; alt?: string };
export type IconPoint = { icon: string; title: string; text: string };
export type Stat = { value: string; label: string };
export type Faq = { q: string; a: string };
export type ServiceItem = {
  id: string;
  title: string;
  text: string;
  cta: string;
  icon: string;
  image?: string;
};

export type PagesContent = {
  heroSlides: HeroSlide[];
  reviews: Review[];
  reviewsMeta: { ratingValue: string; ratingLabel: string; reviewCount: number | string };
  instagramMeta: { handle: string; title: string; subtitle: string };
  instagramPosts: InstagramPost[];
  home: {
    proofStrip: string[];
    whySalvado: {
      eyebrow: string;
      title: string;
      text: string;
      points: IconPoint[];
    };
    catalogSection: { eyebrow: string; title: string; text: string; slugs: string[] };
    selectedSection: { eyebrow: string; title: string; text: string; slugs: string[] };
    servicesSection: {
      eyebrow: string;
      title: string;
      text: string;
      cards: { img: string; title: string; text: string; imgClass?: string }[];
    };
    showroom: {
      eyebrow: string;
      title: string;
      text: string;
      images: ShowroomImage[];
      features: string[];
    };
    finalCta: { eyebrow: string; title: string; text: string; waMessage: string };
  };
  about: {
    hero: { eyebrow: string; title: string; text: string; image: string };
    stats: Stat[];
    sectors: string[];
    leadPoints: IconPoint[];
    showroomImage: string;
    teamImage: string;
    gallery: { src: string; alt: string }[];
  };
  services: {
    hero: { eyebrow: string; title: string; text: string; image: string };
    overview: { eyebrow: string; title: string; text: string };
    items: ServiceItem[];
    installationGallery: { src: string; alt: string; caption: string }[];
    whyPoints: IconPoint[];
    faqs: Faq[];
  };
  contact: {
    heroImage: string;
    showroomImage: string;
  };
  professionalSolutions: ProfessionalSolutions;
  customLuxurySafe: CustomLuxurySafe;
  vaultDoors: VaultPage;
  vaultRooms: VaultPage;
};

export type VaultFigure = { src: string; alt: string; caption?: string; wide?: boolean };

export type VaultSection = {
  heading: string;
  paragraphs?: string[];
  bullets?: string[];
  /** A wide image placed above the list it illustrates. */
  image?: VaultFigure;
  /** An image set beside the section's list or copy. */
  sideImage?: VaultFigure;
  closing?: string;
};

export type VaultPage = {
  seo: { title: string; description: string };
  hero: {
    eyebrow: string;
    title: string;
    tagline: string;
    certification: string;
    image: VaultFigure;
    buttons: SectorLink[];
  };
  sections: VaultSection[];
  /** Installation photograph, labelled work in progress. */
  installation?: VaultFigure;
  cta: { title: string; text: string; button: SectorLink };
  crossLink: { title: string; text: string; button: SectorLink };
  links: SectorLink[];
};

export type LuxuryImage = { src: string; alt: string };

export type CustomLuxurySafe = {
  seo: { title: string; description: string };
  hero: {
    eyebrow: string;
    title: string;
    tagline: string;
    intro: string;
    buttons: SectorLink[];
    image: LuxuryImage;
  };
  trustStrip: Stat[];
  intro: { title: string; text: string };
  gallery: { heading: string; images: LuxuryImage[] };
  craftsmanship: { title: string; text: string; bullets: string[]; images: LuxuryImage[] };
  finishes: { title: string; text: string; bullets: string[]; images: LuxuryImage[] };
  bespokeRange: {
    title: string;
    paragraphs: string[];
    images: LuxuryImage[];
    note?: string;
  };
  closing: { heading: string; paragraphs: string[] }[];
  cta: { title: string; text: string; button: SectorLink };
  links: SectorLink[];
};

export type SectorLink = { label: string; href: string };

export type Sector = {
  icon: string;
  title: string;
  paragraphs: string[];
  links: SectorLink[];
};

export type ProfessionalSolutions = {
  seo: { title: string; description: string };
  hero: {
    eyebrow: string;
    title: string;
    tagline: string;
    paragraphs: string[];
    stats: Stat[];
  };
  sectorsHeading: string;
  sectors: Sector[];
  expertise: {
    title: string;
    intro: string;
    points: string[];
    closing: string;
    /** PS1, shown only once client-site privacy is approved. */
    image?: { src: string; alt: string; caption?: string };
  };
  cta: { title: string; text: string; button: SectorLink };
};

export type SiteConfig = {
  name: string;
  shortName: string;
  tagline: string;
  email: string;
  location: string;
  address: string;
  hours: { weekdays: string; saturday: string };
  phones: {
    landline: { label: string; tel: string };
    whatsapp: { label: string; tel: string; wa: string };
    mobile: { label: string; tel: string };
  };
  socials: { instagram: string; facebook: string };
  maps: string;
  mapsReviews?: string;
  mapsEmbed: string;
};

export const getSiteConfig = cache((): SiteConfig => readJson<SiteConfig>("site.json"));
export const getPagesContent = cache((): PagesContent => readJson<PagesContent>("pages.json"));
