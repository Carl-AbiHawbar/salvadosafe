import "server-only";
import { cache } from "react";
import { readJson } from "./storage";

export type BlogImage = { src: string; alt: string; caption?: string };

export type BlogLink = { label: string; href: string };

export type BlogBulletGroup = { label: string; bullets: string[] };

export type BlogSection = {
  heading: string;
  paragraphs?: string[];
  /** Grouped bullets, used where the copy splits a list under sub-labels. */
  groups?: BlogBulletGroup[];
  bullets?: string[];
  closing?: string;
};

export type BlogArticle = {
  slug: string;
  title: string;
  seo: { title: string; description: string };
  excerpt: string;
  /** Exclusive to the /blog listing card. */
  thumbnail: BlogImage;
  /** Exclusive to this article. */
  hero: BlogImage;
  intro: string[];
  sections: BlogSection[];
  cta: BlogLink;
  links: BlogLink[];
};

export type BlogContent = {
  index: {
    seo: { title: string; description: string };
    eyebrow: string;
    title: string;
    intro: string;
  };
  articles: BlogArticle[];
};

export const getBlog = cache((): BlogContent => readJson<BlogContent>("blog.json"));

export const getArticles = cache((): BlogArticle[] => getBlog().articles);

export function getArticle(slug: string): BlogArticle | undefined {
  return getArticles().find((a) => a.slug === slug);
}
