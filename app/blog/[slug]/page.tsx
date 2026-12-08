import type { Metadata } from "next";
import { notFound } from "next/navigation";
import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { JsonLd } from "@/components/json-ld";
import { ArrowIcon, CheckIcon } from "@/components/icons";
import { getArticle, getArticles } from "@/lib/blog";
import { articleSchema, breadcrumbSchema, pageMetadata } from "@/lib/seo";

export function generateStaticParams() {
  return getArticles().map((article) => ({ slug: article.slug }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}): Promise<Metadata> {
  const { slug } = await params;
  const article = getArticle(slug);
  if (!article) return { title: "Article" };
  return pageMetadata({
    title: article.seo.title.replace(" | Salvado", ""),
    description: article.seo.description,
    path: `/blog/${article.slug}`,
    image: article.hero.src,
  });
}

export default async function BlogArticlePage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const article = getArticle(slug);
  if (!article) notFound();

  return (
    <>
      <JsonLd
        data={articleSchema({
          slug: article.slug,
          title: article.title,
          description: article.seo.description,
          image: article.hero.src,
        })}
      />
      <JsonLd
        data={breadcrumbSchema([
          { name: "Home", path: "/" },
          { name: "Blog", path: "/blog" },
          { name: article.title },
        ])}
      />

      {/* Header */}
      <section className="bg-ink">
        <div className="container-x py-14 md:py-20">
          <nav className="mb-6 flex flex-wrap items-center gap-2 text-[13px] text-white/60">
            <Link href="/" className="hover:text-white">Home</Link>
            <span>/</span>
            <Link href="/blog" className="hover:text-white">Blog</Link>
          </nav>
          <Reveal className="max-w-3xl">
            <h1 className="font-display text-3xl font-bold leading-[1.15] text-white md:text-[44px]">
              {article.title}
            </h1>
            <p className="mt-5 text-[16px] leading-relaxed text-white/75">{article.excerpt}</p>
          </Reveal>
        </div>
      </section>

      {/* Hero image */}
      <section className="bg-ink">
        <div className="container-x pb-14 md:pb-20">
          <Reveal>
            <figure className="overflow-hidden rounded-3xl border border-white/10">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src={article.hero.src}
                alt={article.hero.alt}
                fetchPriority="high"
                className="aspect-[16/9] w-full object-cover"
              />
              {article.hero.caption && (
                <figcaption className="bg-white/5 px-5 py-3 text-[13px] text-white/60">
                  {article.hero.caption}
                </figcaption>
              )}
            </figure>
          </Reveal>
        </div>
      </section>

      {/* Body */}
      <section className="bg-white">
        <div className="container-x py-14 md:py-20">
          <div className="mx-auto max-w-3xl">
            {article.intro.map((text) => (
              <p key={text} className="mt-5 text-[16.5px] leading-relaxed text-ink-2 first:mt-0">
                {text}
              </p>
            ))}

            {article.sections.map((section) => (
              <Reveal key={section.heading} className="mt-12">
                <h2 className="font-display text-[26px] font-bold leading-tight text-ink md:text-[30px]">
                  {section.heading}
                </h2>
                {section.paragraphs?.map((text) => (
                  <p key={text} className="mt-4 text-[16px] leading-relaxed text-ink-2">
                    {text}
                  </p>
                ))}
                {section.groups?.map((group) => (
                  <div key={group.label} className="mt-6">
                    <p className="text-[15px] font-semibold text-ink">{group.label}</p>
                    <ul className="mt-3 space-y-2.5">
                      {group.bullets.map((bullet) => (
                        <li key={bullet} className="flex gap-3 text-[15.5px] leading-relaxed text-ink-2">
                          <CheckIcon width={18} height={18} className="mt-1 shrink-0 text-brand" />
                          <span>{bullet}</span>
                        </li>
                      ))}
                    </ul>
                  </div>
                ))}
                {section.bullets && (
                  <ul className="mt-5 space-y-2.5">
                    {section.bullets.map((bullet) => (
                      <li key={bullet} className="flex gap-3 text-[15.5px] leading-relaxed text-ink-2">
                        <CheckIcon width={18} height={18} className="mt-1 shrink-0 text-brand" />
                        <span>{bullet}</span>
                      </li>
                    ))}
                  </ul>
                )}
                {section.closing && (
                  <p className="mt-5 text-[16px] leading-relaxed text-ink-2">{section.closing}</p>
                )}
              </Reveal>
            ))}

            {/* CTA and related links */}
            <Reveal className="mt-14 rounded-3xl border border-line bg-surface p-7 md:p-9">
              <Link
                href={article.cta.href}
                className="inline-flex items-center gap-2 rounded-full bg-brand px-6 py-3 text-[15px] font-semibold text-white transition-colors hover:bg-brand/90"
              >
                {article.cta.label}
                <ArrowIcon width={16} height={16} />
              </Link>
              <p className="mt-7 text-[11px] font-bold uppercase tracking-[0.16em] text-muted">Explore</p>
              <ul className="mt-3 flex flex-wrap gap-2">
                {article.links.map((link) => (
                  <li key={link.href}>
                    <Link
                      href={link.href}
                      className="inline-flex items-center gap-1.5 rounded-full border border-line bg-white px-3 py-1.5 text-[12.5px] font-semibold text-ink transition-colors hover:border-brand hover:text-brand"
                    >
                      {link.label}
                      <ArrowIcon width={13} height={13} />
                    </Link>
                  </li>
                ))}
              </ul>
            </Reveal>
          </div>
        </div>
      </section>
    </>
  );
}
