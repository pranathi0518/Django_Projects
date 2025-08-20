$repos = @(
  "exp-1","exp-2","exp-3","exp-4","exp-5","exp-6","exp-7","exp-8","exp-9","exp-10",
  "grids_proj","sort_project","scart_project","register_project",
  "models_project","loginout_project","formsproject","filtering_project",
  "emailproj","djangoenv","dbproject","d_project","crud_project",
  "cookies_project","carousels_project","carousels","bootstrap_project"
)

foreach ($repo in $repos) {
    Write-Host "Adding $repo ..."
    git remote add $repo https://github.com/pranathi0518/$repo.git
    git fetch $repo
    if (git ls-remote --heads $repo main) {
        git subtree add --prefix=$repo $repo main -m "Add $repo"
    }
    elseif (git ls-remote --heads $repo master) {
        git subtree add --prefix=$repo $repo master -m "Add $repo"
    }
    else {
        Write-Host "⚠️  Could not find main or master branch for $repo"
    }
}
