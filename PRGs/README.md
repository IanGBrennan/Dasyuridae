# PRGs

Per-sample reference FASTA files and the sheets that list them.

- `Genus_species_voucher.fasta` – one file per BPA sample.
- `Genus_species_voucher_SAMEA….fasta` – the 79 Dasyuridae genomes from NCBI BioProject PRJEB39788 (`genomic.fna.gz`, unzipped). Contigs are named by target locus (e.g. `>ENSSHAP00000000010`).
- `PRG_Input.csv` – `sample_id,prg_file` table mapping each sample to its FASTA (paths refer to the HPC scratch location).
- `Sminthopsis_PRGs.csv` – equivalent table for *Sminthopsis*.
- `read_depth_statistics.csv` – per-sample read depth across loci.
- `PRJEB39788_genomes_RENAMED.zip` – zipped copy of the renamed PRJEB39788 genomes.
