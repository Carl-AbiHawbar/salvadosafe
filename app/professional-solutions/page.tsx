import Link from "next/link";
import { SectionHeading } from "@/components/sections";
import { Reveal } from "@/components/reveal";
import { getPagesContent } from "@/lib/content";
import {
  ArrowIcon,
  BuildingIcon,
  CheckIcon,
  CompassIcon,
  ConstructionIcon,
  GemIcon,
  HotelIcon,
  LandmarkIcon,
} from "@/components/icons";
import { pageMetadata } from "@/lib/seo";

const SECTOR_ICONS: Record<string, typeof GemIcon> = {
  gem: GemIcon,
  landmark: LandmarkIcon,
  construction: ConstructionIcon,
  building: BuildingIcon,
  hotel: HotelIcon,
  compass: CompassIcon,
};

const content = getPagesContent().professionalSolutions;

export const metadata = pageMetadata({
  title: content.seo.title.replace(" | Salvado", ""),
  description: content.seo.description,
  path: "/professional-solutions",
  keywords: [
    "professional security Lebanon",
    "bank security Lebanon",
    "jewellery store safe Lebanon",
    "hotel safes Lebanon",
  ],
});

export default function ProfessionalSolutionsPage() {
  const { hero, sectorsHeading, sectors, expertise, cta } = content;

  return (
    <>
      {/* Hero */}
      <section className="bg-ink">
        <div className="container-x py-16 md:py-24 lg:py-28">
          <Reveal className="max-w-3xl">
            <p className="mb-4 text-[12px] font-bold uppercase tracking-[0.18em] text-brand">{hero.eyebrow}</p>
            <h1 className="font-display text-4xl font-bold leading-[1.1] text-white md:text-[48px]">
              {hero.title}
            </h1>
            <p className="mt-5 text-[17px] font-medium leading-relaxed text-white/80">{hero.tagline}</p>
            {hero.paragraphs.map((text) => (
              <p key={text} className="mt-4 text-[15.5px] leading-relaxed text-white/70">
                {text}
              </p>
            ))}
          </Reveal>
          <div className="mt-12 grid gap-6 sm:grid-cols-3">
            {hero.stats.map((stat, i) => (
              <Reveal key={stat.label} delay={i * 70}>
                <div className="rounded-2xl border border-white/15 bg-white/5 p-5">
                  <p className="font-display text-3xl font-bold text-white">{stat.value}</p>
                  <p className="mt-1 text-[13px] leading-snug text-white/70">{stat.label}</p>
                </div>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      {/* Sectors */}
      <section className="bg-white">
        <div className="container-x py-16 md:py-24">
          <Reveal>
            <SectionHeading eyebrow="Industries" title={sectorsHeading} />
          </Reveal>
          <div className="mt-14 grid gap-6 lg:grid-cols-2">
            {sectors.map((sector, i) => {
              const Icon = SECTOR_ICONS[sector.icon] ?? GemIcon;
              return (
                <Reveal key={sector.title} delay={(i % 2) * 80}>
                  <article className="flex h-full flex-col rounded-2xl border border-line bg-white p-6 shadow-card transition-all duration-300 hover:border-brand/30 hover:shadow-soft md:p-8">
                    <span className="flex h-12 w-12 items-center justify-center rounded-xl bg-brand/10 text-brand">
                      <Icon width={24} height={24} />
                    </span>
                    <h3 className="mt-5 font-display text-[22px] font-bold leading-tight text-ink">
                      {sector.title}
                    </h3>
                    {sector.paragraphs.map((text) => (
                      <p key={text} className="mt-3 text-[14.5px] leading-relaxed text-ink-2">
                        {text}
                      </p>
                    ))}
                    <div className="mt-auto pt-6">
                      <p className="text-[11px] font-bold uppercase tracking-[0.16em] text-muted">Explore</p>
                      <ul className="mt-3 flex flex-wrap gap-2">
                        {sector.links.map((link) => (
                          <li key={link.href}>
                            <Link
                              href={link.href}
                              className="inline-flex items-center gap-1.5 rounded-full border border-line px-3 py-1.5 text-[12.5px] font-semibold text-ink transition-colors hover:border-brand hover:text-brand"
                            >
                              {link.label}
                              <ArrowIcon width={13} height={13} />
                            </Link>
                          </li>
                        ))}
                      </ul>
                    </div>
                  </article>
                </Reveal>
              );
            })}
          </div>
        </div>
      </section>

      {/* Expertise and confidentiality */}
      <section className="bg-surface">
        <div className="container-x grid items-start gap-12 py-16 md:py-24 lg:grid-cols-2">
          <Reveal className="min-w-0">
            <h2 className="font-display text-[30px] font-bold leading-tight text-ink md:text-[36px]">
              {expertise.title}
            </h2>
            <p className="mt-5 text-[15.5px] leading-relaxed text-ink-2">{expertise.intro}</p>
            <ul className="mt-6 space-y-3">
              {expertise.points.map((point) => (
                <li key={point} className="flex gap-3 text-[14.5px] leading-relaxed text-ink-2">
                  <CheckIcon width={18} height={18} className="mt-0.5 shrink-0 text-brand" />
                  <span>{point}</span>
                </li>
              ))}
            </ul>
            <p className="mt-6 text-[15.5px] font-medium leading-relaxed text-ink">{expertise.closing}</p>
          </Reveal>
          {expertise.image && (
            <Reveal delay={80} className="min-w-0">
              <figure className="overflow-hidden rounded-3xl border border-line bg-white shadow-card">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img
                  src={expertise.image.src}
                  alt={expertise.image.alt}
                  loading="lazy"
                  className="aspect-[4/3] w-full object-cover"
                />
                {expertise.image.caption && (
                  <figcaption className="px-5 py-4 text-[13px] text-muted">{expertise.image.caption}</figcaption>
                )}
              </figure>
            </Reveal>
          )}
        </div>
      </section>

      {/* Closing CTA */}
      <section className="bg-ink">
        <div className="container-x py-16 text-center md:py-20">
          <Reveal>
            <h2 className="font-display text-[30px] font-bold text-white md:text-[36px]">{cta.title}</h2>
            <p className="mx-auto mt-4 max-w-2xl text-[15.5px] leading-relaxed text-white/75">{cta.text}</p>
            <Link
              href={cta.button.href}
              className="mt-8 inline-flex items-center gap-2 rounded-full bg-brand px-7 py-3 text-[15px] font-semibold text-white transition-colors hover:bg-brand/90"
            >
              {cta.button.label}
              <ArrowIcon width={16} height={16} />
            </Link>
          </Reveal>
        </div>
      </section>
    </>
  );
}
