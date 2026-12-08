import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { ArrowIcon, CheckIcon } from "@/components/icons";
import type { VaultPage } from "@/lib/content";

function Figure({
  image,
  className = "",
}: {
  image: { src: string; alt: string; caption?: string };
  className?: string;
}) {
  return (
    <figure className={`overflow-hidden rounded-3xl border border-line bg-surface shadow-card ${className}`}>
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img src={image.src} alt={image.alt} loading="lazy" className="w-full object-contain" />
      {image.caption && (
        <figcaption className="px-5 py-3 text-[13px] text-muted">{image.caption}</figcaption>
      )}
    </figure>
  );
}

export function VaultPageBody({ content }: { content: VaultPage }) {
  const { hero, sections, installation, cta, crossLink, links } = content;

  return (
    <>
      {/* Hero */}
      <section className="bg-ink">
        <div className="container-x grid items-center gap-12 py-16 md:py-24 lg:grid-cols-2">
          <Reveal className="min-w-0">
            <p className="mb-4 text-[12px] font-bold uppercase tracking-[0.18em] text-brand">
              {hero.eyebrow}
            </p>
            <h1 className="font-display text-4xl font-bold leading-[1.1] text-white md:text-[46px]">
              {hero.title}
            </h1>
            <p className="mt-5 text-[16.5px] leading-relaxed text-white/80">{hero.tagline}</p>
            <p className="mt-6 inline-block rounded-full border border-white/20 px-4 py-2 text-[12.5px] font-semibold tracking-wide text-white/75">
              {hero.certification}
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              {hero.buttons.map((button, i) => (
                <Link
                  key={button.href}
                  href={button.href}
                  className={
                    i === 0
                      ? "inline-flex items-center gap-2 rounded-full bg-brand px-6 py-3 text-[15px] font-semibold text-white transition-colors hover:bg-brand/90"
                      : "inline-flex items-center gap-2 rounded-full border border-white/25 px-6 py-3 text-[15px] font-semibold text-white transition-colors hover:border-white"
                  }
                >
                  {button.label}
                  <ArrowIcon width={16} height={16} />
                </Link>
              ))}
            </div>
          </Reveal>
          <Reveal delay={80} className="min-w-0">
            <div className="overflow-hidden rounded-3xl border border-white/10 bg-white/5">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src={hero.image.src}
                alt={hero.image.alt}
                fetchPriority="high"
                className="w-full object-contain"
              />
            </div>
          </Reveal>
        </div>
      </section>

      {/* Body */}
      <section className="bg-white">
        <div className="container-x py-16 md:py-24">
          <div className="mx-auto max-w-4xl">
            {sections.map((section) => (
              <Reveal key={section.heading} className="mt-14 first:mt-0">
                <h2 className="font-display text-[26px] font-bold leading-tight text-ink md:text-[32px]">
                  {section.heading}
                </h2>
                {section.paragraphs?.map((text) => (
                  <p key={text} className="mt-4 text-[16px] leading-relaxed text-ink-2">
                    {text}
                  </p>
                ))}

                {/* A wide manufacturer image sits above the list it illustrates. */}
                {section.image && <Figure image={section.image} className="mt-7" />}

                {section.bullets && (
                  <div className={section.sideImage ? "mt-6 grid gap-7 md:grid-cols-[1.4fr_1fr]" : "mt-6"}>
                    <ul className="space-y-2.5">
                      {section.bullets.map((bullet) => (
                        <li key={bullet} className="flex gap-3 text-[15.5px] leading-relaxed text-ink-2">
                          <CheckIcon width={18} height={18} className="mt-1 shrink-0 text-brand" />
                          <span>{bullet}</span>
                        </li>
                      ))}
                    </ul>
                    {section.sideImage && <Figure image={section.sideImage} className="self-start" />}
                  </div>
                )}

                {!section.bullets && section.sideImage && (
                  <Figure image={section.sideImage} className="mt-7" />
                )}

                {section.closing && (
                  <p className="mt-5 text-[16px] font-medium leading-relaxed text-ink">{section.closing}</p>
                )}
              </Reveal>
            ))}

            {installation && (
              <Reveal className="mt-14">
                <Figure image={installation} />
              </Reveal>
            )}
          </div>
        </div>
      </section>

      {/* Cross link */}
      <section className="bg-surface">
        <div className="container-x py-14 md:py-16">
          <Reveal className="mx-auto max-w-3xl text-center">
            <h2 className="font-display text-[24px] font-bold text-ink md:text-[28px]">{crossLink.title}</h2>
            <p className="mt-3 text-[15.5px] leading-relaxed text-ink-2">{crossLink.text}</p>
            <Link
              href={crossLink.button.href}
              className="mt-6 inline-flex items-center gap-2 rounded-full border border-line bg-white px-6 py-3 text-[15px] font-semibold text-ink transition-colors hover:border-brand hover:text-brand"
            >
              {crossLink.button.label}
              <ArrowIcon width={16} height={16} />
            </Link>
          </Reveal>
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
