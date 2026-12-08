import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { LuxuryGallery } from "@/components/luxury-gallery";
import { ArrowIcon, CheckIcon } from "@/components/icons";
import type { CustomLuxurySafe } from "@/lib/content";

/** Warm champagne accent used across this page, per the handover's art direction. */
const CHAMPAGNE = "#d8c9a8";

export function CustomLuxurySafePage({ content }: { content: CustomLuxurySafe }) {
  const { hero, trustStrip, intro, gallery, craftsmanship, finishes, bespokeRange, closing, cta, links } =
    content;

  return (
    <>
      {/* Hero — dark charcoal */}
      <section className="bg-[#1a1a1c]">
        <div className="container-x grid items-center gap-12 py-16 md:py-24 lg:grid-cols-2">
          <Reveal className="min-w-0">
            <p
              className="mb-4 text-[12px] font-bold uppercase tracking-[0.2em]"
              style={{ color: CHAMPAGNE }}
            >
              {hero.eyebrow}
            </p>
            <h1 className="font-display text-4xl font-bold leading-[1.08] text-white md:text-[52px]">
              {hero.title}
            </h1>
            <p className="mt-5 text-[17px] font-medium leading-relaxed text-white/80">{hero.tagline}</p>
            <p className="mt-4 text-[15.5px] leading-relaxed text-white/65">{hero.intro}</p>
            <div className="mt-8 flex flex-wrap gap-3">
              {hero.buttons.map((button, i) => (
                <Link
                  key={button.href}
                  href={button.href}
                  className={
                    i === 0
                      ? "inline-flex items-center gap-2 rounded-full px-6 py-3 text-[15px] font-semibold text-[#1a1a1c] transition-opacity hover:opacity-90"
                      : "inline-flex items-center gap-2 rounded-full border border-white/25 px-6 py-3 text-[15px] font-semibold text-white transition-colors hover:border-white"
                  }
                  style={i === 0 ? { backgroundColor: CHAMPAGNE } : undefined}
                >
                  {button.label}
                  <ArrowIcon width={16} height={16} />
                </Link>
              ))}
            </div>
          </Reveal>
          <Reveal delay={80} className="min-w-0">
            <div className="overflow-hidden rounded-3xl border border-white/10">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src={hero.image.src}
                alt={hero.image.alt}
                fetchPriority="high"
                className="aspect-[4/5] w-full object-cover"
              />
            </div>
          </Reveal>
        </div>

        {/* Trust strip */}
        <div className="border-t border-white/10">
          <div className="container-x grid gap-6 py-8 sm:grid-cols-3">
            {trustStrip.map((item) => (
              <div key={item.label} className="text-center sm:text-left">
                <p className="font-display text-[20px] font-bold" style={{ color: CHAMPAGNE }}>
                  {item.value}
                </p>
                <p className="mt-1 text-[13px] text-white/60">{item.label}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Intro + collection gallery — dark, so the safes read as they do in the showroom */}
      <section className="bg-[#1a1a1c]">
        <div className="container-x pb-16 md:pb-24">
          <Reveal className="max-w-3xl">
            <h2 className="font-display text-[30px] font-bold leading-tight text-white md:text-[36px]">
              {intro.title}
            </h2>
            <p className="mt-5 text-[15.5px] leading-relaxed text-white/70">{intro.text}</p>
          </Reveal>
          <Reveal className="mt-12">
            <LuxuryGallery id="collection" images={gallery.images} columns={3} />
          </Reveal>
        </div>
      </section>

      {/* Craftsmanship */}
      <section className="bg-[#141416]">
        <div className="container-x py-16 md:py-24">
          <Reveal className="max-w-3xl">
            <h2 className="font-display text-[30px] font-bold leading-tight text-white md:text-[36px]">
              {craftsmanship.title}
            </h2>
            <p className="mt-5 text-[15.5px] leading-relaxed text-white/70">{craftsmanship.text}</p>
            <ul className="mt-7 grid gap-3 sm:grid-cols-2">
              {craftsmanship.bullets.map((bullet) => (
                <li key={bullet} className="flex gap-3 text-[14.5px] leading-relaxed text-white/75">
                  <CheckIcon width={18} height={18} className="mt-0.5 shrink-0" style={{ color: CHAMPAGNE }} />
                  <span>{bullet}</span>
                </li>
              ))}
            </ul>
          </Reveal>
          <Reveal className="mt-12">
            <LuxuryGallery images={craftsmanship.images} columns={3} />
          </Reveal>
        </div>
      </section>

      {/* Finishes */}
      <section className="bg-[#1a1a1c]">
        <div className="container-x py-16 md:py-24">
          <Reveal className="max-w-3xl">
            <h2 className="font-display text-[30px] font-bold leading-tight text-white md:text-[36px]">
              {finishes.title}
            </h2>
            <p className="mt-5 text-[15.5px] leading-relaxed text-white/70">{finishes.text}</p>
            <ul className="mt-7 grid gap-3 sm:grid-cols-2">
              {finishes.bullets.map((bullet) => (
                <li key={bullet} className="flex gap-3 text-[14.5px] leading-relaxed text-white/75">
                  <CheckIcon width={18} height={18} className="mt-0.5 shrink-0" style={{ color: CHAMPAGNE }} />
                  <span>{bullet}</span>
                </li>
              ))}
            </ul>
          </Reveal>
          <Reveal className="mt-12">
            <LuxuryGallery images={finishes.images} columns={3} />
          </Reveal>
        </div>
      </section>

      {/* Bespoke across the wider range */}
      <section className="bg-white">
        <div className="container-x py-16 md:py-24">
          <Reveal className="max-w-3xl">
            <h2 className="font-display text-[30px] font-bold leading-tight text-ink md:text-[36px]">
              {bespokeRange.title}
            </h2>
            {bespokeRange.paragraphs.map((text) => (
              <p key={text} className="mt-4 text-[15.5px] leading-relaxed text-ink-2">
                {text}
              </p>
            ))}
          </Reveal>
          <div className="mt-10 grid gap-5 sm:grid-cols-2">
            {bespokeRange.images.map((image, i) => (
              <Reveal key={image.src} delay={i * 80}>
                <figure className="overflow-hidden rounded-3xl border border-line bg-surface shadow-card">
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img
                    src={image.src}
                    alt={image.alt}
                    loading="lazy"
                    className="aspect-[4/3] w-full object-cover"
                  />
                </figure>
              </Reveal>
            ))}
          </div>
          {bespokeRange.note && (
            <p className="mt-5 text-[13px] text-muted">{bespokeRange.note}</p>
          )}

          {closing.map((block) => (
            <Reveal key={block.heading} className="mx-auto mt-14 max-w-3xl">
              <h3 className="font-display text-[24px] font-bold leading-tight text-ink md:text-[28px]">
                {block.heading}
              </h3>
              {block.paragraphs.map((text) => (
                <p key={text} className="mt-4 text-[15.5px] leading-relaxed text-ink-2">
                  {text}
                </p>
              ))}
            </Reveal>
          ))}
        </div>
      </section>

      {/* Closing CTA */}
      <section className="bg-[#1a1a1c]">
        <div className="container-x py-16 text-center md:py-20">
          <Reveal>
            <h2 className="font-display text-[30px] font-bold text-white md:text-[36px]">{cta.title}</h2>
            <p className="mx-auto mt-4 max-w-2xl text-[15.5px] leading-relaxed text-white/70">{cta.text}</p>
            <Link
              href={cta.button.href}
              className="mt-8 inline-flex items-center gap-2 rounded-full px-7 py-3 text-[15px] font-semibold text-[#1a1a1c] transition-opacity hover:opacity-90"
              style={{ backgroundColor: CHAMPAGNE }}
            >
              {cta.button.label}
              <ArrowIcon width={16} height={16} />
            </Link>
            <ul className="mt-10 flex flex-wrap justify-center gap-2">
              {links.map((link) => (
                <li key={link.href}>
                  <Link
                    href={link.href}
                    className="inline-flex items-center gap-1.5 rounded-full border border-white/20 px-3.5 py-1.5 text-[12.5px] font-semibold text-white/80 transition-colors hover:border-white hover:text-white"
                  >
                    {link.label}
                    <ArrowIcon width={13} height={13} />
                  </Link>
                </li>
              ))}
            </ul>
          </Reveal>
        </div>
      </section>
    </>
  );
}
