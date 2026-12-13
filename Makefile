.PHONY: clean dry-run help

clean:
	@find . -type f \( -name "*.aux" -o -name "*.log" -o -name "*.out" -o -name "*.toc" \) -print -delete

dry-run:
	@find . -type f \( -name "*.aux" -o -name "*.log" -o -name "*.out" -o -name "*.toc" \) -print

help:
	@echo "Uso:"
	@echo "  make dry-run  Muestra los archivos *.aux, *.log, *.out y *.toc a eliminar"
	@echo "  make clean    Elimina los archivos *.aux, *.log, *.out y *.toc"
