# Dasyuridae

![Dasyurid](Dasyurid.png)

Phylogenomics of dasyurid marsupials (family Dasyuridae) from exon-capture data. The project combines newly sequenced samples from Bioplatforms Australia (BPA) with the publicly available Dasyuridae exon-capture assemblies from NCBI BioProject [PRJEB39788](https://www.ncbi.nlm.nih.gov/bioproject/690434), using a marsupial exon-capture target set (loci named `ENSSHAP…`, after *Sarcophilus harrisii* Ensembl proteins).

## Repository layout

| Directory | Contents |
|-----------|----------|
| [Alignments/](Alignments) | Per-locus alignments (Dasyuridae, *Planigale*, *Sminthopsis*), concatenated alignments, and alignment summary statistics |
| [Data/](Data) | Inputs: BPA data packages (reads and metadata), assemblies, and the target exon file |
| [ExonCap_Info/](ExonCap_Info) | Exon-capture target sequences, adaptor sequences, and a reference exon-capture assembly |
| [PRGs/](PRGs) | Per-sample reference FASTA files, including the 79 Dasyuridae genomes from PRJEB39788, plus input sheets |
| [Sample_Sheets/](Sample_Sheets) | Sample sheets and metadata tables for the BPA samples |
| [Scripts/](Scripts) | Helper scripts for preparing metadata and sample sheets |
| [Trees/](Trees) | Gene trees and concatenated / summary-method (ASTRAL, hASTRAL) species trees |
| [Zipped_Sharing/](Zipped_Sharing) | Zipped data bundles for sharing |

Each directory has its own README with more detail.

## Notes

- Contigs in the PRJEB39788 genome FASTA files are named by target locus (e.g. `>ENSSHAP00000000010`) rather than their GenBank CAJ accession.
- PRJEB39788 files are named `Genus_species_voucher_SAMEA….fasta`.
- Large files (reads, zips) may be better tracked with Git LFS or excluded before pushing.

